from django.urls import path
from . import views

app_name = "tools"

urlpatterns = [
    path("", views.index, name="index"),
    path("binomial/", views.binomial_view, name="binomial"),
    path("geometric/", views.geometric_view, name="geometric"),
    path("poisson/", views.poisson_view, name="poisson"),
    path("normal/", views.normal_view, name="normal"),
]
