from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse
from ..forms import LoginForm, RegisterForm


class RoleBasedLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        user = self.request.user
        if user.role == "student":
            return reverse("accounts:dashboard")
        elif user.role == "teacher":
            return reverse("accounts:dashboard")
        elif user.role == "parent":
            return reverse("accounts:dashboard")
        return reverse("accounts:dashboard")


def logout_view(request):
    logout(request)
    return redirect("core:home")


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("accounts:dashboard")
    return render(request, "accounts/register.html", {"form": form})