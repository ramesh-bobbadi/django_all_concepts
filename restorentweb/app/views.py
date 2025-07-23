from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def homepage(request):
    home = loader.get_template('home.html')
    return HttpResponse(home.render())

def menupage(request):
    menu=loader.get_template('view_menu.html')
    return HttpResponse(menu.render())

def contactform(request):
    contact=loader.get_template('contact.html')
    return HttpResponse(contact.render())

def aboutpage(request):
    about=loader.get_template('about.html')
    return HttpResponse(about.render())

def menulist(request):
    return render(request,'menulist.html')

def contact(request):
    return render(request,'contact.html')