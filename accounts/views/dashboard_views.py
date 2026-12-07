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
    # Match by the student_user link on Child (set in admin)
    lessons = (
        Lesson.objects.filter(student__student_user=user)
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

from django.shortcuts import get_object_or_404


@login_required
def report_detail(request, pk):
    from ..models import Report
    report = get_object_or_404(
        Report.objects.select_related("child"),
        pk=pk,
    )
    # Authorization: only the parent of the child, or the child's student user, can view
    is_parent = report.child.parent == request.user
    is_student = report.child.student_user == request.user
    if not (is_parent or is_student or request.user.is_staff):
        from django.http import Http404
        raise Http404("Report not found")
    return render(request, "accounts/report_detail.html", {"report": report})


@login_required
def lesson_detail(request, pk):
    from ..models import Lesson
    from django.utils import timezone
    lesson = get_object_or_404(
        Lesson.objects.select_related("student", "teacher"),
        pk=pk,
    )
    is_parent = lesson.student.parent == request.user
    is_student = lesson.student.student_user == request.user
    is_teacher = lesson.teacher == request.user
    if not (is_parent or is_student or is_teacher or request.user.is_staff):
        from django.http import Http404
        raise Http404("Lesson not found")

    past_lessons = (
        Lesson.objects.filter(student=lesson.student, start_time__lt=timezone.now())
        .select_related("teacher")
        .order_by("-start_time")[:10]
    )
    return render(request, "accounts/lesson_detail.html", {
        "lesson": lesson,
        "past_lessons": past_lessons,
    })
