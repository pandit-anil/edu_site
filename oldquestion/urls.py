from django.urls import path
from . import views

urlpatterns = [
    path('old-question/', views.old_ques, name="oldexam"),
    path('old-parts/<int:id>/', views.ques_part, name="oldmcqpart"),
    path('old-result/<int:id>/', views.quiz_view, name="oldquizview"),
]
