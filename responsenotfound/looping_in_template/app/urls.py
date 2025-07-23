from django.urls import path
from . import views

urlpatterns = [
    path('user/',views.user),
    path('homepage/',views.home)
]
