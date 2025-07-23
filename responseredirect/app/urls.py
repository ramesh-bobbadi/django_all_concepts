from django.urls import path
from . import views

urlpatterns = [
path('',views.nicknames,name='nicknames'),
path('utube/',views.utube,name='youtube'),
path('fakegram/',views.fakegram,name='instagram'),
path('snappy/',views.snappy,name='snapchart'),
path('redirect/mybook/',views.mybook,name='facebook'),
path('redirect/',views.redirect)
]
