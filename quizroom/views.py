import json
from pathlib import Path

from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse


BANK_DIRECTORY = Path(__file__).with_name("question_banks")
BANK_FILES = ("cpe301-chapter-01.json", "csc311.json")
MODULE_ONE_TOPICS = (
    ("introduction", "What is an information system?"),
    ("history", "History of communication and information systems"),
    ("data-information-knowledge", "Data, information and knowledge"),
    ("quality", "Information quality and value"),
    ("information-flow", "Decisions and information flow"),
    ("critical-thinking", "Sources and critical thinking"),
    ("components", "Systems and their components"),
    ("classifications-and-models", "System types and models"),
    ("system-performance", "System performance"),
    ("revision", "Revision questions"),
    ("sources", "Course materials"),
)


def home(request):
    banks = [json.loads((BANK_DIRECTORY / name).read_text(encoding="utf-8")) for name in BANK_FILES]
    archived_questions = json.loads((BANK_DIRECTORY / "archived-questions.json").read_text(encoding="utf-8"))
    return render(request, "quizroom/index.html", {
        "question_banks": banks,
        "archived_questions": archived_questions,
    })


def csc311_module_one(request, topic=None):
    pages = [
        {"slug": slug, "title": title, "url": reverse("csc311_module_one_topic", args=[slug])}
        for slug, title in MODULE_ONE_TOPICS
    ]
    selected = topic or pages[0]["slug"]
    index = next((index for index, page in enumerate(pages) if page["slug"] == selected), None)
    if index is None:
        raise Http404("Study page not found")

    return render(request, "quizroom/csc311_module_one.html", {
        "pages": pages,
        "page": pages[index],
        "page_number": index + 1,
        "previous_page": pages[index - 1] if index > 0 else None,
        "next_page": pages[index + 1] if index + 1 < len(pages) else None,
        "topic_template": f"quizroom/csc311/module_one/{selected}.html",
        "is_entry": topic is None,
    })


def health(request):
    return HttpResponse("ok", content_type="text/plain")
