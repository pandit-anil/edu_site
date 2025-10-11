from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('', views.Home_page , name="index"),
    path('notes/', views.notes_category, name="notes"),
    path('contact/', views.contact_view, name="contact"),
    path('subject/<int:id>/', views.subjects, name="subject"),
    path('note-view/<int:id>/', views.note_view, name="noteview"),
    path('about/', about.as_view(), name="about"),
  
]
