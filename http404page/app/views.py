from django.shortcuts import render
from django.http import Http404,HttpResponse

def homepage(request,id):
    if id == 'homepage':
      return render(request,'home.html')
    else:
        raise Http404()
   