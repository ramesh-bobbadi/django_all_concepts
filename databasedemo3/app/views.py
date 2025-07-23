from django.shortcuts import render
from .models import Condidate
from django.http import HttpResponse

def models_data(request):
    data=Condidate.objects.all()[0]
    return HttpResponse(data.consal)

