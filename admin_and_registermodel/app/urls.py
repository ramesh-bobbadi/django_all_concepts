from django.urls import path
from . import views

urlpatterns = [
    path('reviewpage/',views.reviewpage,name='reveiwpage')
]
