from django.shortcuts import render
from django.http import HttpResponse

stu_data=['ramesh','saipavan','chendu','chanti','anusha','sathyavathi']
collage_id=['954238']

def eligible_condidate(request):
    return render(request,'eligible_condidates.html',{'data':stu_data,'collage_id':'954238'})
