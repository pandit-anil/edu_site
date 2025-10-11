from django.urls import path

from . import views
urlpatterns = [
    path('logout/', views.user_logout, name='userlogout'),
    path('register/', views.user_register, name='register'),
    path('login/', views.user_login, name='userlogin'),
]
