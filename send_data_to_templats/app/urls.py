from django.urls import path
from . import views

urlpatterns = [
    path('user/',views.user),
    path('orderpage/',views.orderspage)
]
