from django.shortcuts import render
from .forms import BinomialForm, GeometricForm, PoissonForm, NormalForm
from .logic import binomial, geometric, poisson, normal


def index(request):
    return render(request, "tools/index.html")


def binomial_view(request):
    form = BinomialForm(request.POST or None)
    context = {"form": form}
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        mode = data["mode"]
        k = (data["k"], data["k2"]) if mode == "between" else data["k"]
        result = binomial.binomial_calc(data["n"], data["p"], k, mode)
        context.update(result)
    return render(request, "tools/binomial.html", context)


def geometric_view(request):
    form = GeometricForm(request.POST or None)
    context = {"form": form}
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        context.update(geometric.geometric_calc(data["p"], data["k"], data["mode"]))
    return render(request, "tools/geometric.html", context)


def poisson_view(request):
    form = PoissonForm(request.POST or None)
    context = {"form": form}
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        mode = data["mode"]
        k = (data["k"], data["k2"]) if mode == "between" else data["k"]
        context.update(poisson.poisson_calc(data["lam"], k, mode))
    return render(request, "tools/poisson.html", context)


def normal_view(request):
    form = NormalForm(request.POST or None)
    context = {"form": form}
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        context.update(normal.normal_calc(data["mu"], data["sigma"], data["mode"], data["a"], data.get("b")))
    return render(request, "tools/normal.html", context)
