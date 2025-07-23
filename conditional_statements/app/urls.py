from django.urls import path
from . import views

urlpatterns = [
    path("eligible_list/",views.eligible_condidate,name='eligible_condidates')
]
