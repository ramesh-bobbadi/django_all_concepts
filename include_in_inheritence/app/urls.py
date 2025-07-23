from django.urls import path
from . import views

urlpatterns = [
    path('homepage/',views.homepage,name='homepage'),
    path('dealspage/',views.daelspage,name='dealspage'),
    path('basepage/',views.basepage)
]
