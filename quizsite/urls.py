from django.urls import path

from quizroom.views import csc311_module_one, health, home


urlpatterns = [
    path("", home, name="home"),
    path("study/csc311/module-1/", csc311_module_one, name="csc311_module_one"),
    path("health/", health, name="health"),
]
