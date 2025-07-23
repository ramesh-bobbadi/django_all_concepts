from django.shortcuts import render
from django.http import HttpResponse

students = [
    {'sno':1,'name': 'Ramesh', 'roll_number': '22NQ1A0542', 'math': '85'},
    {'sno':2,'name': 'Sita', 'roll_number': '22NQ1A0543', 'math': '78'},
    {'sno':3,'name': 'Amit', 'roll_number': '22NQ1A0544', 'math': '82'},
    {'sno':4,'name': 'Divya', 'roll_number': '22NQ1A0545', 'math': '91'},
    {'sno':5,'name': 'Kiran', 'roll_number': '22NQ1A0546', 'math': '88'},
    {'sno':6,'name': 'Ravi', 'roll_number': '22NQ1A0547', 'math': '79'},
    {'sno':7,'name': 'Meena', 'roll_number': '22NQ1A0548', 'math': '76'},
    {'sno':8,'name': 'Anil', 'roll_number': '22NQ1A0549', 'math': '92'},
    {'sno':9,'name': 'Lakshmi', 'roll_number': '22NQ1A0550', 'math': '87'},
    {'sno':10,'name': 'Vikram', 'roll_number': '22NQ1A0551', 'math': '89'},
]

def user(request):
    return HttpResponse('hi there')

def home(request):
    return render(request,'homepage.html',{'students':students})
