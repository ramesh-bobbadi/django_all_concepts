from django.shortcuts import render
from .models import Student,Course

def studentpage(request):
    student=Student.objects.all()
    return render(request,'modeldata.html',{'studata':student})