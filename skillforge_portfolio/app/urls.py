from django.urls import path
from . import views

urlpatterns = [
    path('data/',views.showdata,name='showdata'),
    path('homepage/',views.homepage,name='homepage'),
    path('aboutpage/',views.aboutpage,name='aboutpage'),
    path('coursespage/',views.coursespage,name='coursespage'),
    path('contactpage/',views.contactpage,name='contactpage')
]
