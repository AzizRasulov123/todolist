from django.contrib.auth import logout, login
from django.shortcuts import render, redirect

from apps.users.forms import LoginForm, RegistrationForm


def show_login_page(request):
    if request.method =='POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user is not None:
                login(request, user)
                return redirect('main:home')
    else:
        form = LoginForm()
    context = {
        'form': form,
    }
    return render(request, 'users/login.html', context)


def show_registration_page(request):
    if request.method == 'POST':
        form = RegistrationForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('main:home')
    else:
        form = RegistrationForm()

    context = {
            'form': form,
    }
    return render(request, 'users/registration.html', context)

def show_logout_page(request):
    logout(request)
    return redirect('main:home')