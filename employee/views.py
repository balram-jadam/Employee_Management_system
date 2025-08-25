from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import EmployeeModel
from .forms import EmployeeForm


# Create your views here.

@login_required(login_url='/login/')
def homepage(request):
    return render(request,'employee/home.html')

def indexpage(request):
    return render(request,'employee/index.html')

def register_views(request):
    if request.method == 'POST':
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        conpassword=request.POST['conpassword']
        
        if password != conpassword:
            messages.error(request,'password does not match')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request,'email already register')
            
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
            )
        user.save()
        return redirect('login')
    return render(request,'employee/register.html')

def login_views(request):
    if request.method == "POST":
        username= request.POST['username']
        password=request.POST['password']
        
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            return redirect('login')
    return render(request,'employee/login.html')

def logout_views(request):
    logout(request)
    return redirect('login')

def contact_views(reaquest):
    return render(reaquest,'employee/contact.html')

def addemployee(request):
    if request.method =='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('addemp')
    else:
        form = EmployeeForm()
    return render(request,'employee/addemployee.html',{'form':form})


def showallemployees(request):
    employees=EmployeeModel.objects.all()
    return render(request,'employee/showall.html',{'employees':employees})


def update_view(request,pk):
    student=EmployeeModel.objects.get(pk=pk)
    if request.method =='POST':
        form = EmployeeForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            
            return redirect('showall')
    else:
        form = EmployeeForm(instance=student)
        
    return render(request,'employee/update.html',{'form':form})

def delete_view(request,pk):
    employee = EmployeeModel.objects.get(pk=pk)
    employee.delete()
    return redirect('showall')