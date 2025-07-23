from django.shortcuts import render
from .models import Review
def reviewpage(request):
    data=Review.objects.all()
    return render(request,'review.html',{'data':data})