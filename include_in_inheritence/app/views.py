from django.shortcuts import render

# Create your views here.

def homepage(request):
    return render(request,'home.html')

def daelspage(request):
    return render(request,'deals.html')

def basepage(request):
    return render(request,'base.html')