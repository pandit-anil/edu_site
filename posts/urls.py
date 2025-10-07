from django.urls import path
from .views import *

urlpatterns = [
    path('', index.as_view() , name="index"),
    path('education', education.as_view(), name="education"),
    path('contact', contact.as_view(), name="contact"),
    path('about', about.as_view(), name="about"),
    path('college', college.as_view(), name="college"),
    path('blog', blog.as_view(), name='blog')
]
