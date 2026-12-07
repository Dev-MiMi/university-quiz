import json
from pathlib import Path

from django.http import HttpResponse
from django.shortcuts import render


BANK_DIRECTORY = Path(__file__).with_name("question_banks")
BANK_FILES = ("cpe301-chapter-01.json", "csc311.json")


def home(request):
    banks = [json.loads((BANK_DIRECTORY / name).read_text(encoding="utf-8")) for name in BANK_FILES]
    archived_questions = json.loads((BANK_DIRECTORY / "archived-questions.json").read_text(encoding="utf-8"))
    return render(request, "quizroom/index.html", {
        "question_banks": banks,
        "archived_questions": archived_questions,
    })


def csc311_module_one(request):
    return render(request, "quizroom/csc311_module_one.html")


def health(request):
    return HttpResponse("ok", content_type="text/plain")
