from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('', index.as_view() , name="index"),
    path('notes/', views.notes_category, name="notes"),
    path('contact/', contact.as_view(), name="contact"),
    path('subject/<int:id>/', views.subjects, name="subject"),
    path('note-view/<int:id>/', views.note_view, name="noteview"),
    path('about/', about.as_view(), name="about"),
    path('college/', college.as_view(), name="college"),
    path('blog/', blog.as_view(), name='blog')
]
