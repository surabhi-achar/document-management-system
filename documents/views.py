from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import DocumentForm
from .models import Document


@login_required
def upload_document(request):

    if request.method == "POST":

        form = DocumentForm(request.POST, request.FILES)

        if form.is_valid():

            document = form.save(commit=False)
            document.uploaded_by = request.user
            document.save()

            return redirect("document_list")

    else:
        form = DocumentForm()

    return render(request, "documents/upload.html", {"form": form})


@login_required
def document_list(request):

    query = request.GET.get("search")

    if query:
        documents = Document.objects.filter(
            uploaded_by=request.user,
            title__icontains=query
        )
    else:
        documents = Document.objects.filter(uploaded_by=request.user)

    return render(
        request,
        "documents/list.html",
        {
            "documents": documents
        }
    )

@login_required
def delete_document(request, id):

    document = Document.objects.get(
        id=id,
        uploaded_by=request.user
    )

    document.delete()

    return redirect("document_list")