from django.shortcuts import render
from django.http import HttpResponse
from .models import  CompanyInfo

def showdata(request):
    data=CompanyInfo.objects.all().values()
    return HttpResponse(data)

def homepage(request):
    return render(request,'home.html')

def aboutpage(request):
    return render(request,'about.html')

def coursespage (request):
    return render(request,'courses.html')

def contactpage(request):
    return render(request,'contact.html')