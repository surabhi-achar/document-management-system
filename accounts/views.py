from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from .forms import RegisterForm
from documents.models import Document


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()

            return redirect("login")

    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


def user_login(request):

    if request.method == "POST":

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")

            user = authenticate(username=username, password=password)

            if user:

                login(request, user)
                return redirect("dashboard")

    else:
        form = AuthenticationForm()

    return render(request, "accounts/login.html", {"form": form})

def dashboard(request):

    if not request.user.is_authenticated:
        return redirect("login")

    documents = Document.objects.filter(uploaded_by=request.user)

    total_documents = documents.count()

    pdf_count = documents.filter(file__iendswith=".pdf").count()

    docx_count = documents.filter(file__iendswith=".docx").count()

    txt_count = documents.filter(file__iendswith=".txt").count()

    return render(
        request,
        "accounts/dashboard.html",
        {
            "total_documents": total_documents,
            "pdf_count": pdf_count,
            "docx_count": docx_count,
            "txt_count": txt_count,
        },
    )


def user_logout(request):

    logout(request)
    return redirect("login")