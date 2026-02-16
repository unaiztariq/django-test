from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import patient,apply
from django.contrib.auth.forms import UserCreationForm



def home(request):
    user_id= -1
    if request.method == "GET":
        name= request.GET.get("name")
        return render(request,"organization/home.html",{"name":name})
    elif request.method == "POST":
        name= request.POST.get("name")
        user_id= patient.objects.all().count()+1
        insurance= request.POST.get("insurance")
        clinic= request.POST.get("clinic")
        claims= request.POST.get("claims")
        
        patient.objects.create(user_id=user_id,name=name,insurance=insurance,clinic=clinic,claims=claims)
        
    
    return render(request,"organization/home.html",{"num":user_id})

def admin_func(request):
    applys = apply.objects.get(accept=False)
    
    if request.method == "POST":
        for i in applys:
            if request.POST.get(i):
                apply.objects.filter(name=i.name,disease=i.disease).update(accept=True)
        
        return redirect("/")
        
    return render(request,"organization/admin.html",{"apply":applys})

def apply_func(request):
    if request.method == "POST":
        name= request.POST.get("name")
        gender= request.POST.get("gender")
        disease= request.POST.get("disease")
        service= request.POST.get("service")
        
        apply.objects.create(name=name,gender=gender,disease=disease,service=service)
        return redirect("/")
        

    return render(request,"organization/apply.html")


def login(request):
    error=""
    if request.method == "POST":
        sign = request.POST.get("sign")
        username= request.POST.get("name")
        password= request.POST.get("password")
        
        if sign =="up":
            
                user = User.objects.filter(username=username)
                if len(user)>=1:
                    error = "User already exists."
                else:
                    user = User.objects.create(username=username,password=password)
                    login(user)
                    return redirect("/")
           
            
            
        elif sign =="in":
            check = User.objects.filter(username=username,password=password).exists()
            if check is not None:
                user = User.objects.get(username=username,password=password)
                login(user)
                return render(request,"organization/home.html")
            else:
                error = "False Information"
                
    return render(request,"organization/login.html",{"error":error})



def logout(request):
    logout(request.user)
    return render(request,"organization/login.html")


    