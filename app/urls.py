from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path("register/", views.register, name="register"),
    path("notes/<int:note_id>/", views.view_note, name="view_note"),
    path("search/", views.search_notes, name="search_notes"),
]
