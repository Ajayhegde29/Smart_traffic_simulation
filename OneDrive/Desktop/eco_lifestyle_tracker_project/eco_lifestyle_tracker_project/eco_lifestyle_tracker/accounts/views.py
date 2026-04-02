from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm, LoginForm


def auth_view(request):
    """Single page with login + register tabs."""
    if request.user.is_authenticated:
        return redirect("/")

    login_form = LoginForm(request)
    register_form = RegisterForm()
    active_tab = "login"

    if request.method == "POST":
        if "auth_action" in request.POST and request.POST["auth_action"] == "register":
            active_tab = "register"
            register_form = RegisterForm(request.POST)
            if register_form.is_valid():
                register_form.save()
                messages.success(request, "Account created! Please sign in.")
                active_tab = "login"
                register_form = RegisterForm()
        else:
            active_tab = "login"
            login_form = LoginForm(request, data=request.POST)
            if login_form.is_valid():
                login(request, login_form.get_user())
                messages.success(request, "Login successful.")
                return redirect("/")

    return render(request, "accounts/auth.html", {
        "login_form": login_form,
        "register_form": register_form,
        "active_tab": active_tab,
    })


# Keep old URLs working — redirect to unified page
def register_view(request):
    return auth_view(request)


def login_view(request):
    return auth_view(request)


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "Logged out.")
    return redirect("/accounts/login/")
