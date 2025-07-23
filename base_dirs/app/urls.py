from django.urls import path
from . import views

urlpatterns = [
    path('user/',views.user,name='user'),
    path('local/',views.local,name='local'),
     path('global1/',views.global1,name='global1')
]
