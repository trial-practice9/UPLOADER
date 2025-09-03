# app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Repository, UploadedFile
from .forms import RepositoryForm, FileUploadForm

# 📌 Repository create karne ka view
def create_repository(request):
    if request.method == "POST":
        form = RepositoryForm(request.POST)
        if form.is_valid():
            repo = form.save(commit=False)
            repo.owner = request.user
            repo.save()
            return redirect("repo_detail", repo_id=repo.id)
    else:
        form = RepositoryForm()
    return render(request, "create_repository.html", {"form": form})
# 📌 Repository detail + files upload ka view
def repo_detail(request, repo_id):
    repo = get_object_or_404(Repository, id=repo_id)

    if request.method == "POST":
        # input ka name="files" hai, isliye getlist("files")
        files = request.FILES.getlist("files")
        if files:
            for f in files:
                UploadedFile.objects.create(repository=repo, file=f)
            return redirect("repo_detail", repo_id=repo.id)

    uploaded_files = repo.files.all()
    return render(
        request,
        "repo_detail.html",
        {
            "repo": repo,
            "uploaded_files": uploaded_files,
        }
    )
