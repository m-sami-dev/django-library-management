"""URL routing for the pages app."""

from django.urls import path

from . import views

app_name = "pages"

urlpatterns = [
    # URL route: / -> home page
    path("", views.home, name="home"),

    # URL route: /about/ -> about page
    path("about/", views.about, name="about"),

    # URL route: /contact/ -> contact page
    path("contact/", views.contact, name="contact"),
]
