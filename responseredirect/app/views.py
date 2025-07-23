from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from django.template import loader

def nicknames(request):
    nickname=loader.get_template('nicknames.html')
    return HttpResponse(nickname.render())

def utube(request):
    return HttpResponseRedirect('https://www.youtube.com')

def fakegram(request):
    return HttpResponseRedirect('https://www.instagram.com')

def snappy(request):
    return HttpResponseRedirect('https://www.snapchat.com')

def mybook(request):
    return HttpResponseRedirect('https://www.facebook.com')

def redirect(request):
     return HttpResponseRedirect('mybook/')