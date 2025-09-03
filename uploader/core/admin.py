# app/admin.py
from django.contrib import admin
from .models import Repository, UploadedFile

class UploadedFileInline(admin.TabularInline):   # Repo ke andar hi files show
    model = UploadedFile
    extra = 1


@admin.register(Repository)
class RepositoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "owner", "created_at")
    search_fields = ("name", "owner__username")
    list_filter = ("created_at", "owner")
    inlines = [UploadedFileInline]


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ("id", "repository", "file", "uploaded_at")
    search_fields = ("repository__name",)
    list_filter = ("repository", "uploaded_at")
