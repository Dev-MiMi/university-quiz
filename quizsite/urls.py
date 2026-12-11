from django.urls import path

from quizroom.study_guides import STUDY_GUIDES
from quizroom.views import health, home, module_one, numerical_chapter, textbook, textbook_file, textbook_source


urlpatterns = [
    path("", home, name="home"),
    path("study/csc307/source/<slug:slug>/", numerical_chapter, name="numerical_chapter"),
    path("health/", health, name="health"),
]

for course in STUDY_GUIDES:
    prefix = f"study/{course}/module-1/"
    urlpatterns += [
        path(prefix, textbook, {"course": course}, name=f"{course}_module_one"),
        path(f"{prefix}selection.pdf", textbook_file, {"course": course}, name=f"{course}_textbook_file"),
        path(f"{prefix}source.pdf", textbook_source, {"course": course}, name=f"{course}_textbook_source"),
        path(f"{prefix}notes/", module_one, {"course": course}, name=f"{course}_notes"),
        path(f"{prefix}<slug:topic>/", module_one, {"course": course}, name=f"{course}_module_one_topic"),
    ]

urlpatterns += [
    path("study/<slug:course>/module-<int:module>/", textbook, name="reading"),
    path("study/<slug:course>/module-<int:module>/selection.pdf", textbook_file, name="reading_file"),
]
