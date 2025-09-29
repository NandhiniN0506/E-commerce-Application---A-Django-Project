from unittest import loader
from django.http import HttpResponse
from django.shortcuts import render
from .models import Collection , Product
# Create your views here.
def collection_display(request):
    s = Collection.objects.all().values()
    return render(request, 'Collection_view.html' , {'mymember' : s})


def product_display(request):
    p = Product.objects.all().values()
    return render(request , 'Product_view.html' , {'member' : p})


def testing(request):
  context = {
    'fruits': ['Apple', 'Banana', 'Cherry'],   
  }
  return render(request , 'template.html' , {'f' : context['fruits']})
