from django.db import models
from django.contrib.auth.models import User
import os


def repo_file_path(instance, filename):
    """
    Har repository ke liye alag folder create karega.
    Example:
    repositories/<repo_id>/<filename>
    """
    return os.path.join("repositories", str(instance.repository.id), filename)


class Repository(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="repositories")
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.owner.username}/{self.name}"


class UploadedFile(models.Model):
    repository = models.ForeignKey(Repository, on_delete=models.CASCADE, related_name="files")

    file = models.FileField(upload_to=repo_file_path)  # dynamic path
    relative_path = models.CharField(max_length=500, blank=True) 
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
