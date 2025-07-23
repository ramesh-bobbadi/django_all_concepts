from django.shortcuts import render
from django.http import HttpResponse,HttpResponseNotFound
from django.template import loader
def user_verfy(request,id):
    if(id == 'myportfolio'):
       portfolio=loader.get_template('potfolio.html')
       return HttpResponse(portfolio.render())
    else:
        pagenotfound=loader.get_template('pagenotfound.html')
        return HttpResponseNotFound(pagenotfound.render())