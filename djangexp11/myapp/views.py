
from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse("You are at Home page")
def firstpage(request):
    return HttpResponse("You are at d3first-page")
def secondpage(request):
    return HttpResponse("You are at d3second-page")
def template(request):
    return render(request,'myapp/temp.html')

