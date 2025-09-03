from django.shortcuts import render
from .models import Condidate
from django.http import HttpResponse

def models_data(request):
    data=Condidate.objects.all()[3]
    return HttpResponse(data.conname)

def home(request):
    return render(request,"home.html")

