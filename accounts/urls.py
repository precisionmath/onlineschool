from django.urls import path
from .views import RoleBasedLoginView, logout_view, register_view, dashboard

app_name = "accounts"

urlpatterns = [
    path("login/", RoleBasedLoginView.as_view(), name="login"),
    path("logout/", logout_view, name="logout"),
    path("register/", register_view, name="register"),
    path("dashboard/", dashboard, name="dashboard"),
]