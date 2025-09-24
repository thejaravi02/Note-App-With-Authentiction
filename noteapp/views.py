from django.shortcuts import render,redirect
from .forms import RegistrationForm,Addnote
from django.contrib import messages
from .models import note
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            messages.success(request,'User Registration Successfull')
            return redirect('dashboard')
    else:
        form=RegistrationForm()
    return render(request,'noteapp/register.html',{'form':form})

@login_required
def createnote(request):
    if request.method == 'POST':
        form=Addnote(request.POST)
        if form.is_valid():
            note=form.save(commit=False)
            note.user=request.user
            note.save()
            messages.success(request,"Note created successfully!")
            return redirect('dashboard')
    else:
        form=Addnote()
    return render(request,'noteapp/createnote.html',{'form':form})

@login_required
def dashboard(request):
    notes=note.objects.filter(user=request.user)
    return render(request,'noteapp/dashboard.html',{'notes':notes})
