from django.urls import path
from . import views

urlpatterns = [
    path('studentpage/',views.studentpage,name='studentpage'),
]
