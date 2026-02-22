from django.urls import path

from . import views
urlpatterns = [
    path("", views.main_page, name="main_page"),
    path("articles", views.articles, name="articles_pages"),
    path("articles/<slug:slug>", views.details, name="details_page")
]