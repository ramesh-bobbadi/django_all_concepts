from django.urls import path
from . import views
urlpatterns=[
    path('home/',views.user_request),
    path('<int:id>/',views.post)
]