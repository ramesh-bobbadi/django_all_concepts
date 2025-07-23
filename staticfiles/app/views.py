from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

def dtlresponse(request):
    dtltemplate=loader.get_template('home.html')
    return HttpResponse(dtltemplate.render())

