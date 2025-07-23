from django.urls import path
from . import views

urlpatterns = [
    path('wish/',views.user,name='username'),
    path('reverse_response/',views.response),
]
