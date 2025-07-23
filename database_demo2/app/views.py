from django.shortcuts import render
from .models import Student

# Create your views here.
def students(request):
    student_data=Student.objects.all()
    return render(request,'student.html',{'student':student_data})
