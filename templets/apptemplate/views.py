from django.shortcuts import render
from django.template import loader
from django.http import HttpResponse

def home(request):
    home=loader.get_template('home.html')
    return HttpResponse(home.render())

def about(request):
    about=loader.get_template('about.html')
    return HttpResponse(about.render())

def project(request):
    pro=loader.get_template('services.html')
    return HttpResponse(pro.render()) 

def easyrender(request):
    return render(request,'home.html')