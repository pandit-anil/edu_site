from django.urls import path
from . import views

urlpatterns = [
    path('mcq-topic/', views.mcq_topic, name="mcqtopic"),
    path('mcq-parts/<int:id>/', views.mcq_part, name="mcqpart"),
    path('mcq-result/<int:id>/', views.quiz_view, name="quizview"),
 
]
