from django.shortcuts import render
from django.http  import HttpResponse

data=[
    {
        'orderid':'#1005',
        'customername':'Saipavan',
        'item':'dryfish',
        'quantity':1,
        'status':'preparing'
    }
]

def user(request):
    return HttpResponse(data[0]['orderid'])

def orderspage(request):
    return render(request,'home.html',{'data':data})
