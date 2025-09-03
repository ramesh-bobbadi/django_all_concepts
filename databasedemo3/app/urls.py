from django.urls import path
from . import views

urlpatterns = [
    path('modle_data/',views.models_data,name='modeldata'),
    path('home/',views.home,name='homepage')
]
