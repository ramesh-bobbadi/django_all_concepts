from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse

def user(request):
      display=f'''
       <div>
        <h1>this is url diplayed by reverse() function</h1>
         <h1>{reverse('username')}</h1>
       </div>
    
      '''
      return HttpResponse(display)
  
def response(request):
    return HttpResponse(reverse('username'))

def temp(request):
    return render(request,'home.html')
  
