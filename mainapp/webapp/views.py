from django.http import HttpResponse 
from django.shortcuts import render

# Create your views here.
def index(request): 

    return render(request, "index.html") 


def placement(request): 

    return render(request, "placement.html") 

def hostel(request): 

    return render(request, "hostel.html") 

def contact(request): 

    return render(request, "contact.html") 

