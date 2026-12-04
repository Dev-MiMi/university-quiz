from django.urls import path

from quizroom.views import health, home


urlpatterns = [
    path("", home, name="home"),
    path("health/", health, name="health"),
]
