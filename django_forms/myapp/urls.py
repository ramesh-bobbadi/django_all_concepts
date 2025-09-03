from django.urls import path
from . import views

urlpatterns = [
    path('homepage/',views.home_view,name='home'),
    path('contactpage/',views.contact_view,name='contact') ,
    path('submitedpage/',views.contact_success_view,name='submited'),
]
