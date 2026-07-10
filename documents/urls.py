from django.urls import path
from . import views

urlpatterns = [
    path("upload/", views.upload_document, name="upload_document"),
    path("documents/", views.document_list, name="document_list"),
    path("delete/<int:id>/", views.delete_document, name="delete_document"),
]