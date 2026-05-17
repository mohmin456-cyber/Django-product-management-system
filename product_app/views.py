from django.shortcuts import render, redirect
from .models import *
from .forms import *



def home(req):
    products = ProductModel.objects.all()
    
    context ={
    'product':products
    }
    return render(req, 'categoryAdd.html', context)


def categoryAdd(req):
    if req.method == 'POST':
        form = CategoryForm(req.POST)
        if form.is_valid():
            form.save()
    
    categorys = CategoryModel.objects.all()
    form = CategoryForm()

    context = {
    'form':form, 'category':categorys
    }
    return render(req,'categoryAdd.html',context)


def categoryEdit(req,id):
    get_id = CategoryModel.objects.get(id=id)
    
    if req.method == 'POST':
        form = CategoryForm(req.POST, instance=get_id)
        if form.is_valid():
            form.save()
            return redirect('categoryAdd')
        
    form = CategoryForm(instance=get_id)
    
    context = {
    'form':form,
    }
    return render(req, 'categoryEdit.html', context)


def categoryDelete(request, id):
    CategoryModel.objects.get(id=id).delete()
    return redirect('categoryAdd')



def productAdd(req):
    if req.method == 'POST':
        form = ProductForm(req.POST)
        if form.is_valid():
            form.save()
    
    products = ProductModel.objects.all()
    form = ProductForm()

    context = {
    'form':form, 'product':products
    }
    return render(req,'productAdd.html',context)


def productEdit(req,id):
    get_id = ProductModel.objects.get(id=id)
    
    if req.method == 'POST':
        form = ProductForm(req.POST, instance=get_id)
        if form.is_valid():
            form.save()
            return redirect('productAdd')
        
    form = ProductForm(instance=get_id)
    
    context = {
    'form':form,
    }
    return render(req, 'productEdit.html', context)


def productDelete(request, id):
    ProductModel.objects.get(id=id).delete()
    return redirect('productAdd')