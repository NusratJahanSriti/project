from django.shortcuts import render
from .models import *
def home(request):
    context = {}
    return render(request, "myApp/home.html",context)

def products(request):
    products = Product.objects.all()
    context = {'products':products}
    return render(request, "myApp/products.html",context)
