from django.urls import path
from .views import (
    RoleBasedLoginView,
    logout_view,
    register_view,
    dashboard,
    report_detail,
    lesson_detail,
    lesson_create,
    lesson_edit,
)

app_name = "accounts"

urlpatterns = [
    path("login/", RoleBasedLoginView.as_view(), name="login"),
    path("logout/", logout_view, name="logout"),
    path("register/", register_view, name="register"),
    path("dashboard/", dashboard, name="dashboard"),
    path("reports/<int:pk>/", report_detail, name="report_detail"),
    path("lessons/<int:pk>/", lesson_detail, name="lesson_detail"),
    path("lessons/new/", lesson_create, name="lesson_create"),
    path("lessons/<int:pk>/edit/", lesson_edit, name="lesson_edit"),
]
