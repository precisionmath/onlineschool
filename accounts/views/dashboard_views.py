from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")

@login_required
def student_dashboard(request):
    # Optional extra check: if request.user.role != "student": return redirect(...)
    return render(request, "accounts/student_dashboard.html")