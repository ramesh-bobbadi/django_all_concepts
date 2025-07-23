from django.urls import path
from . import views

urlpatterns = [
    path('homepage/',views.homepage,name='homepage'),
    path('menupage/',views.menupage,name='menupage'),
    path('aboutpage/',views.aboutpage,name='aboutpage'),
    path('menulist',views.menulist,name='menulist'),
    path('contactform/',views.contact,name='contactform')
]
