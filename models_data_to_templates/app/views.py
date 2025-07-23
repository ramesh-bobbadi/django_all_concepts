from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee

def modeldata(request):
    empdata=Employee.objects.all().values()
    return render(request,'model_data.html',{'Data':empdata})

def homepage(request):
    return HttpResponse('hi there')
    
    
