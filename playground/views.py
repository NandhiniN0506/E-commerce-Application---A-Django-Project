from django.shortcuts import render
from django.http import HttpResponse


def say_instance(request):
    return render(request,'instance.html' , {"content" : "nandhini"})
