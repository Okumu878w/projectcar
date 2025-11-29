from django.shortcuts import render,redirect
from .forms import carform
from .models import car
# Create your views here.
def home(request):
    carr=car.objects.all()
    context={"cars":carr}
    return render(request,'app1/index.html',context)


def formy(request):
    item=carform()
    if request.method=="POST":
        item=carform(request.POST)
        if item.is_valid():
            item.save()
            return redirect("home")


    context={"form":item} 
    return render(request,'app1/form.html',context)

def one(request,pk):
    carr=car.objects.get(id=pk)
    context={"cars":carr}
    return render(request,'app1/one.html',context)

def update(request,pk):
    carr=car.objects.get(id=pk)
    item=carform(instance=carr)
    if request.method=="POST":
        item=carform(request.POST,instance=carr)
        if item.is_valid():
            item.save()
            return redirect("home")


    context={"form":item} 
    return render(request,'app1/form.html',context)

def delete(request,pk):
    carr=car.objects.get(id=pk)
    if request.method=="POST":
        carr.delete()
        return redirect("home")
    return render(request,'app1/delete.html')
    