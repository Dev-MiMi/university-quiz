import json
from functools import lru_cache
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from django.conf import settings
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import render
from django.templatetags.static import static
from django.urls import reverse
from django.views.decorators.http import require_safe

from .numerical_readings import BOOK_URL
from .pdf_selections import SourceUnavailable, cached_selection, source_url
from .study_guides import STUDY_GUIDES
from .textbooks import COURSES, READINGS, reading_pages, selection_name, selection_title


BANK_DIRECTORY = Path(__file__).with_name("question_banks")
BANK_FILES = ("cpe301-chapter-01.json", "csc311.json")


def home(request):
    banks = [json.loads((BANK_DIRECTORY / name).read_text(encoding="utf-8")) for name in BANK_FILES]
    archived_questions = json.loads((BANK_DIRECTORY / "archived-questions.json").read_text(encoding="utf-8"))
    return render(request, "quizroom/index.html", {
        "question_banks": banks,
        "archived_questions": archived_questions,
        "study_guides": {
            course: {
                "code": source["code"], "name": source["name"], "source": source.get("catalog_title", source["title"]),
                "readings": [
                    {"label": f'{source["unit"]} {number}', "title": reading["title"],
                     "schedule": reading.get("schedule", ""),
                     "url": reverse("reading", args=[course, number])}
                    for number, reading in READINGS[course].items()
                ],
            }
            for course, source in COURSES.items()
        },
    })


def module_one(request, course, topic=None):
    guide = STUDY_GUIDES[course]
    pages = [
        {"slug": slug, "title": title, "url": reverse(f"{course}_module_one_topic", args=[slug])}
        for slug, title in guide["topics"]
    ]
    selected = topic or pages[0]["slug"]
    index = next((index for index, page in enumerate(pages) if page["slug"] == selected), None)
    if index is None:
        raise Http404("Study page not found")

    return render(request, "quizroom/module_one.html", {
        "course": course,
        "guide": guide,
        "textbook_url": reverse(f"{course}_module_one"),
        "pages": pages,
        "page": pages[index],
        "page_number": index + 1,
        "previous_page": pages[index - 1] if index > 0 else None,
        "next_page": pages[index + 1] if index + 1 < len(pages) else None,
        "topic_template": f"quizroom/{course}/module_one/{selected}.html",
        "is_entry": topic is None,
    })


def _reading(course, module):
    try:
        return READINGS[course][module]
    except KeyError:
        raise Http404("Reading not found")


def _selection_file(course, module, reading):
    if "static_pdf" in reading:
        return Path(__file__).parent / "static" / reading["static_pdf"]
    if settings.TEXTBOOK_DIRECTORY:
        path = Path(settings.TEXTBOOK_DIRECTORY) / selection_name(course, module)
        if path.is_file():
            return path
    return None


@require_safe
def textbook_file(request, course, module=1):
    reading = _reading(course, module)
    if "web_pages" in reading:
        raise Http404("This reading is an online textbook passage")
    path = _selection_file(course, module, reading)
    if path is None:
        try:
            path = cached_selection(course, module, reading)
        except SourceUnavailable:
            return HttpResponse("The assigned PDF is temporarily unavailable.", status=502, content_type="text/plain")
    filename = path.name if "static_pdf" in reading else selection_name(course, module)
    response = FileResponse(path.open("rb"), content_type="application/pdf", filename=filename)
    response["Cache-Control"] = "private, max-age=3600"
    return response


@require_safe
def textbook_source(request, course):
    """Stream the course's shared source PDF through the site's own origin."""
    book = COURSES[course]
    url = source_url(book)
    headers = {"Accept-Encoding": "identity", "User-Agent": "Quizroom/1.0"}
    try:
        source = urlopen(Request(url, method=request.method, headers=headers), timeout=20)
    except (URLError, OSError):
        return HttpResponse("The shared textbook is unavailable.", status=502, content_type="text/plain")

    if source.status != 200 or source.headers.get("Content-Length") != str(book["pdf_bytes"]):
        source.close()
        return HttpResponse("The source PDF did not match this edition.", status=502, content_type="text/plain")
    response_headers = {"Accept-Ranges": "none", "Content-Length": str(book["pdf_bytes"]),
                        "Cache-Control": "private, max-age=86400"}
    if request.method == "HEAD":
        source.close()
        return HttpResponse(headers=response_headers, content_type="application/pdf")
    response = FileResponse(source, headers=response_headers, content_type="application/pdf")
    response.block_size = 65536
    return response


def textbook(request, course, module=1):
    reading = _reading(course, module)
    book = COURSES[course]
    pages = reading_pages(course, reading)
    try:
        number = int(request.GET.get("page", pages[0]["number"]))
        index = next(i for i, p in enumerate(pages) if p["number"] == number)
    except (ValueError, StopIteration):
        raise Http404("Page outside the assigned reading")

    packet = reading.get("static_pdf")
    web = "web_pages" in reading
    if web:
        pages = [{**p, "fallback": reverse("numerical_chapter", args=[p["url"].rstrip("/").split("/")[-1]])}
                 for p in pages]
        original = pages[index]["url"] + "#" + pages[index]["anchor"]
        download = selection = None
    elif packet:
        original = download = selection = static(packet)
    else:
        original = f'https://drive.google.com/file/d/{book["drive_id"]}/view'
        download = reverse(f"{course}_textbook_source")
        selection = reverse("reading_file", args=[course, module])
    return render(request, "quizroom/textbook.html", {
        "course": course, "module": module, "reading": reading,
        "label": f'{book["unit"]} {module}',
        "previous_reading": READINGS[course].get(module - 1),
        "next_reading": READINGS[course].get(module + 1),
        "previous_module": module - 1, "next_module": module + 1,
        "book": book, "web": web,
        "source_title": reading.get("source_title", book["title"]),
        "source_credit": reading.get("credit", book["credit"]),
        "pages": pages,
        "page": pages[index],
        "page_number": index + 1,
        "previous_page": pages[index - 1] if index else None,
        "next_page": pages[index + 1] if index + 1 < len(pages) else None,
        "original_url": original,
        "open_url": original if web else f"{selection}#page={index + 1}",
        "reader_data": {
            "course": course, "module": module, "pages": pages, "index": index,
            "fullLength": book.get("full_length"), "packet": bool(packet), "web": web,
            "selection": selection, "original": original, "download": download,
            "fingerprint": book.get("fingerprint"), "selectionTitle": selection_title(course, module),
        },
    })


@lru_cache(maxsize=24)
def _online_chapter(url):
    if settings.TEXTBOOK_DIRECTORY:
        slug = url.rstrip("/").rsplit("/", 1)[-1]
        saved = Path(settings.TEXTBOOK_DIRECTORY) / "FNC-MATLAB" / f"{slug}.html"
        if saved.is_file() and saved.stat().st_size <= 4_000_000:
            chapter = saved.read_bytes()
            if b"<article" in chapter:
                return chapter
    with urlopen(Request(url, headers={"User-Agent": "Quizroom/1.0"}), timeout=12) as source:
        chapter = source.read(4_000_001)
    if len(chapter) > 4_000_000 or b"<article" not in chapter:
        raise ValueError("Missing textbook chapter")
    return chapter


@require_safe
def numerical_chapter(request, slug):
    url = f"{BOOK_URL}{slug}/"
    if not any(p["url"] == url for topic in READINGS["csc307"].values() for p in topic["web_pages"]):
        raise Http404("Section outside the assigned readings")
    try:
        html = _online_chapter(url)
    except (OSError, ValueError):
        return HttpResponse("The textbook could not be reached.", status=502, content_type="text/plain")
    # The client extracts the assigned passage as inert text; this route never serves executable HTML.
    return HttpResponse(html, content_type="text/plain; charset=utf-8",
                        headers={"Cache-Control": "private, max-age=3600", "X-Content-Type-Options": "nosniff"})


def health(request):
    return HttpResponse("ok", content_type="text/plain")
