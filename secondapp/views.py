from django.http import HttpResponse
from django.shortcuts import render
from .models import contact

# Create your views here.
def homePage(request):
    return render(request,"index.html")

def aboutUs(request):
    return render(request,"aboutUs.html")

def category(request):
    return render(request,"category.html")

def contact_page(request):
    return render(request,"contact.html")

def menulist(request):
    return render(request,"menulist.html")

def service(request):
    return render(request,"ourService.html")

def Testinomial(request):
    return render(request,"Testinomial.html")

def send_response(request):
    name=request.POST["name"]
    email=request.POST["email"]
    number=request.POST["number"]
    address=request.POST["address"]
    
    datas=contact(name=name,email=email,number=number,address=address)
    datas.save()
    
    return HttpResponse("Register Successful")