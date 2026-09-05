from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.shortcuts import render, redirect

def register(request):
    if request.method == "GET":
        return render(request, 'register.html')
    else:
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        assure_password = request.POST.get("assure_password")

        if password != assure_password:
            messages.error(request, "Senhas não Coincidem")
            return render(request, 'register.html')

        user = User.objects.filter(email=email).exists()

        if user:
            return messages.error(request, "Usuário já cadastrado no sistema")

        user = User.objects.create_user(username=username, email=email, password=password)

        login(request, user)

        messages.success(request, f"Usuário {username} cadastrado com sucesso")

        return redirect('home')

def logger(request):
    if request.method == "GET":
        return render(request, 'login.html')
    else:
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Bem vindo de volta, {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Usuário ou senha errada!")
            return render(request, 'login.html')
            

def logger_out(request):
    logout(request)
    messages.info(request, "Você saiu do sistema!")
    return redirect('login')


@login_required
def home(request):
    return render(request, 'home.html')
