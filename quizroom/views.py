import json
from pathlib import Path

from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse

from .study_guides import STUDY_GUIDES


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
                "description": guide["description"],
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
        "pages": pages,
        "page": pages[index],
        "page_number": index + 1,
        "previous_page": pages[index - 1] if index > 0 else None,
        "next_page": pages[index + 1] if index + 1 < len(pages) else None,
        "topic_template": f"quizroom/{course}/module_one/{selected}.html",
        "is_entry": topic is None,
    })


def health(request):
    return HttpResponse("ok", content_type="text/plain")
