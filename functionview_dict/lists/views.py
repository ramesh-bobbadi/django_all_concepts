from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
student_list=[
    {'stuid':506,'stuname':'Ramesh'},
    
    {'stuid':507,'stuname':'Sai'},
    
    {'stuid':508,'stuname':'narasimha'},
]
def student(request):
    home=""
    for stu in student_list:
        home+=f'''
            <div>
            <center>The Student <b>id:{stu['stuid']}</b></center> </br>
            <center>The Student <b>name:{stu['stuname']}</b></center>  
            </div>
        
        '''
    return HttpResponse(f'{home}')