from django.shortcuts import render
from django.http import HttpResponse

def user(request):
    return HttpResponse('hi there')

def local(request):
    return render(request,'local.html')

def global1(request):
    return render(request,'global.html')