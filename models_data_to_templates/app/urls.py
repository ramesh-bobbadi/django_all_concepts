from django.urls import path
from . import views

urlpatterns = [
    path('modeldata/',views.modeldata,name='model_data'),
    path('homepage/',views.homepage,name='homepage')
]
