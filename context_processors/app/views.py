from django.shortcuts import render


def githubhome(request):    
    return render(request, "github.html")

def linkdinhome(request):
    return render(request, "linkdin.html")
