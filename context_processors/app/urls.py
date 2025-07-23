from django.urls import path
from . import views

urlpatterns = [
    path('github/',views.githubhome,name='github'),
    path('linkdin/',views.linkdinhome,name='linkdin')
]
