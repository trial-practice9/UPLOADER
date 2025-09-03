# app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("repo/create/", views.create_repository, name="create_repository"),
    path("repo/<int:repo_id>/", views.repo_detail, name="repo_detail"),
]
