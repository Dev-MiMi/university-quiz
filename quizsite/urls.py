from django.urls import path

from quizroom.study_guides import STUDY_GUIDES
from quizroom.views import health, home, module_one


urlpatterns = [
    path("", home, name="home"),
    path("health/", health, name="health"),
]

for course in STUDY_GUIDES:
    prefix = f"study/{course}/module-1/"
    urlpatterns += [
        path(prefix, module_one, {"course": course}, name=f"{course}_module_one"),
        path(f"{prefix}<slug:topic>/", module_one, {"course": course}, name=f"{course}_module_one_topic"),
    ]
