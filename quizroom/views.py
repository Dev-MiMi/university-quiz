import json
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from django.conf import settings
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_safe

from .study_guides import STUDY_GUIDES
from .textbooks import TEXTBOOKS, reading_pages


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
                "label": guide["label"],
                "description": f'{TEXTBOOKS[course]["title"]} · {TEXTBOOKS[course]["credit"]}',
                "url": reverse(f"{course}_module_one"),
            }
            for course, guide in STUDY_GUIDES.items()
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


def _selection_file(course):
    if settings.TEXTBOOK_DIRECTORY:
        path = Path(settings.TEXTBOOK_DIRECTORY) / f"{course.upper()}-Topic-1-Textbook.pdf"
        if path.is_file():
            return path
    return None


def textbook_file(request, course):
    path = _selection_file(course)
    if path is None:
        raise Http404("Textbook selection unavailable")
    response = FileResponse(path.open("rb"), content_type="application/pdf", filename=path.name)
    response["Cache-Control"] = "private, max-age=3600"
    return response


@require_safe
def textbook_source(request, course):
    """Stream the course's shared source PDF through the site's own origin."""
    book = TEXTBOOKS[course]
    url = f'https://drive.usercontent.google.com/download?id={book["drive_id"]}&export=download&confirm=t'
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


def textbook(request, course):
    book = TEXTBOOKS[course]
    pages = reading_pages(book)
    try:
        number = int(request.GET.get("page", pages[0]["number"]))
        index = next(i for i, p in enumerate(pages) if p["number"] == number)
    except (ValueError, StopIteration):
        raise Http404("Page outside the assigned reading")

    drive_id = book["drive_id"]
    original = f"https://drive.google.com/file/d/{drive_id}/view"
    download = reverse(f"{course}_textbook_source")
    selection = reverse(f"{course}_textbook_file") if _selection_file(course) else None
    return render(request, "quizroom/textbook.html", {
        "course": course,
        "guide": STUDY_GUIDES[course],
        "book": book,
        "pages": pages,
        "page": pages[index],
        "page_number": index + 1,
        "previous_page": pages[index - 1] if index else None,
        "next_page": pages[index + 1] if index + 1 < len(pages) else None,
        "original_url": original,
        "open_url": f"{selection}#page={index + 1}" if selection else f'{original}#page={pages[index]["source"]}',
        "reader_data": {
            "course": course, "pages": pages, "index": index, "fullLength": book["full_length"],
            "selection": selection, "original": original, "download": download,
            "fingerprint": book["fingerprint"],
        },
    })


def health(request):
    return HttpResponse("ok", content_type="text/plain")
