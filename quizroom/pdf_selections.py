"""Extract and cache the assigned pages with section bookmarks."""

from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile, gettempdir
from threading import Lock
from urllib.error import URLError
from urllib.request import Request, urlopen

from pypdf import PdfReader, PdfWriter
from pypdf.errors import PdfReadError
from pypdf.generic import RectangleObject

from .textbooks import COURSES, reading_pages, selection_title


class SourceUnavailable(Exception):
    pass


def source_url(book):
    return f'https://drive.usercontent.google.com/download?id={book["drive_id"]}&export=download&confirm=t'


@contextmanager
def atomic_output(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=destination.parent, delete=False) as output:
        partial = Path(output.name)
    try:
        yield partial
        os.replace(partial, destination)
    finally:
        partial.unlink(missing_ok=True)


def check_edition(pdf, book):
    identity = pdf.trailer.get("/ID")
    if (not identity or identity[0].original_bytes.hex() != book["fingerprint"]
            or len(pdf.pages) != book["full_length"]):
        raise SourceUnavailable("The shared PDF does not match the assigned edition.")


def cache_source(book, destination):
    request = Request(source_url(book), headers={"Accept-Encoding": "identity", "User-Agent": "Quizroom/1.0"})
    with atomic_output(destination) as partial:
        with urlopen(request, timeout=20) as remote, partial.open("wb") as output:
            if remote.read(5) != b"%PDF-":
                raise SourceUnavailable("The shared source is unavailable.")
            output.write(b"%PDF-")
            while chunk := remote.read(65536):
                output.write(chunk)
                if output.tell() > book["pdf_bytes"]:
                    raise SourceUnavailable("Unexpected source file size.")
        if partial.stat().st_size != book["pdf_bytes"]:
            raise SourceUnavailable("The source download was incomplete.")
        with partial.open("rb") as fp:
            check_edition(PdfReader(fp), book)


def write_selection(course, module, reading, source, destination):
    pages = reading_pages(course, reading)
    with source.open("rb") as stream, PdfWriter() as writer:
        pdf = PdfReader(stream)
        check_edition(pdf, COURSES[course])
        writer.add_metadata({"/Title": selection_title(course, module), "/Author": COURSES[course]["credit"]})
        for i, entry in enumerate(pages):
            page = writer.add_page(pdf.pages[entry["source"] - 1], excluded_keys=["/Annots", "/AA", "/B"])
            top, bottom = entry["clip"]
            if top or bottom != 1:
                # Match the visible page used by PDF.js, even when a print bleed box extends past it.
                media, crop = page.mediabox, page.cropbox
                left, lower = max(media.left, crop.left), max(media.bottom, crop.bottom)
                right, upper = min(media.right, crop.right), min(media.top, crop.top)
                box = RectangleObject((left, lower, right, upper)) if left < right and lower < upper else media
                page.cropbox = RectangleObject((box.left, box.top - box.height * bottom,
                                                box.right, box.top - box.height * top))
            if not i or entry["section"] != pages[i - 1]["section"]:
                writer.add_outline_item(title=entry["section"], page_number=i)
        with atomic_output(destination) as partial:
            writer.write(partial)


_locks = {course: Lock() for course in COURSES}


def cached_selection(course, module, reading):
    book = COURSES[course]
    cache = Path(gettempdir()) / "quizroom-readings" / book["fingerprint"]
    version = sha256(json.dumps(reading, sort_keys=True).encode()).hexdigest()[:16]
    selection = cache / f"{module}-{version}.pdf"
    with _locks[course]:
        if selection.is_file():
            return selection
        source = cache / "source.pdf"
        try:
            if not source.is_file():
                cache_source(book, source)
            write_selection(course, module, reading, source, selection)
        except (URLError, OSError, EOFError, PdfReadError) as error:
            raise SourceUnavailable("The assigned PDF is temporarily unavailable.") from error
    return selection
