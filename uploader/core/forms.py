# app/forms.py
from django import forms
from .models import Repository, UploadedFile
from django.forms.widgets import ClearableFileInput


# custom widget for multiple file + folder support
class MultiFileFolderInput(ClearableFileInput):
    allow_multiple_selected = True

    def __init__(self, attrs=None):
        final_attrs = {"multiple": True}
        if attrs:
            final_attrs.update(attrs)
        # 👇 add both attributes for files + folders
        final_attrs["webkitdirectory"] = True
        final_attrs["directory"] = True
        super().__init__(attrs=final_attrs)


class RepositoryForm(forms.ModelForm):
    class Meta:
        model = Repository
        fields = ["name", "description"]


class FileUploadForm(forms.ModelForm):
    class Meta:
        model = UploadedFile
        fields = ["file"]
        widgets = {
            "file": MultiFileFolderInput()
        }
