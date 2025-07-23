from django.urls import path
from . import views

urlpatterns = [
    path('user/',views.user,name='user'),
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('base/',views.base,name='base'),
]
