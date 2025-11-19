
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.models import User  


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()      
            login(request, user)    
            return redirect('homepage') 
    
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            '''
            if request.POST['next']:
                redirect(request.POST['next'])'''
            return redirect ('homepage')
    else:
        form = AuthenticationForm() 
    
    return render(request, 'users/login.html', {'form': form, 'next': request.GET.get('next')})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('homepage')

def lista_usuarios(request):
    usuarios = User.objects.all() 
    return render(request, 'users/lista.html', {'usuarios': usuarios})

