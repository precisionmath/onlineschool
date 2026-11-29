from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils import timezone
from ..models import Child, Lesson, Report


@login_required
def dashboard(request):
    user = request.user

    if user.role == "parent":
        return _parent_dashboard(request, user)
    elif user.role == "student":
        return _student_dashboard(request, user)
    elif user.role == "teacher":
        return _teacher_dashboard(request, user)
    elif user.role == "admin" or user.is_staff:
        return _admin_dashboard(request, user)

    # Unknown role — send home
    return redirect("core:home")


def _parent_dashboard(request, user):
    children = user.children.prefetch_related("reports", "lessons")
    upcoming = (
        Lesson.objects.filter(student__parent=user, start_time__gte=timezone.now())
        .select_related("student", "teacher")
        .order_by("start_time")[:5]
    )
    recent_reports = (
        Report.objects.filter(child__parent=user).select_related("child")[:5]
    )
    return render(request, "accounts/dashboard_parent.html", {
        "children": children,
        "upcoming_lessons": upcoming,
        "recent_reports": recent_reports,
    })


def _student_dashboard(request, user):
    # For now, students see lessons assigned to any child with their email.
    # When you build proper student->child links, replace this filter.
    lessons = (
        Lesson.objects.filter(student__parent__email=user.email)
        .select_related("teacher", "student")
        .order_by("start_time")
    )
    today = timezone.now().date()
    upcoming = lessons.filter(start_time__date__gte=today)[:10]
    return render(request, "accounts/dashboard_student.html", {
        "upcoming_lessons": upcoming,
        "all_lessons_count": lessons.count(),
    })


def _teacher_dashboard(request, user):
    today = timezone.now().date()
    upcoming = (
        Lesson.objects.filter(teacher=user, start_time__date__gte=today)
        .select_related("student")
        .order_by("start_time")[:10]
    )
    from enquiries.models import TrialEnquiry
    enquiries = TrialEnquiry.objects.filter(
        handled_by=user, contacted=False
    ).order_by("-created_at")[:10]
    unclaimed = TrialEnquiry.objects.filter(
        handled_by__isnull=True, contacted=False
    ).order_by("-created_at")[:5]
    return render(request, "accounts/dashboard_teacher.html", {
        "upcoming_lessons": upcoming,
        "enquiries": enquiries,
        "unclaimed_enquiries": unclaimed,
    })


def _admin_dashboard(request, user):
    from enquiries.models import TrialEnquiry
    return render(request, "accounts/dashboard_admin.html", {
        "total_enquiries": TrialEnquiry.objects.count(),
        "uncontacted": TrialEnquiry.objects.filter(contacted=False).count(),
        "total_children": Child.objects.count(),
        "total_lessons": Lesson.objects.count(),
    })