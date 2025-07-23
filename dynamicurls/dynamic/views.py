from django.shortcuts import render
from django.http import HttpResponse
students=[
    {'id':501,'name':'Saipavan'},
    {'id':502,'name':'Ramesh'},
    {'id':503,'name':'Narishma'},
    {'id':504,'name':'guptha'},
    {'id':505,'name':'chendu'}
    
]
# Create your views here.
def user_request(request):
    display=''
    for stu in students:
        display+=f'''
        <center>
         <a href="/dynamic/{stu['id']}">
            <h1>{stu['id']}</h1></a>
            <h1>{stu['name']}</h1>
        </center>
        
        '''
    return HttpResponse(display)

def post(request,id):
    for ids in students:
        if ids['id'] ==id:
            stuid=ids
            break
    html=f'''
    <div>
    <h1>{stuid['id']}</h1>
    <h1>{stuid['name']}
    </div>
    
    '''
    
    return HttpResponse(html)

