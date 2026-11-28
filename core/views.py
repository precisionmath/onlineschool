from django.shortcuts import render

# Create your views here.
from django.shortcuts import render


def home(request):
    context = {
        "school_name": "Precision Online School",
        "tagline": "Learn with precision. Teach with confidence.",
    }
    return render(request, "core/home.html", context)


def about(request):
    return render(request, "core/about.html")