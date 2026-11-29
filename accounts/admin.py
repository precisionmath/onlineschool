from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import User, Profile, Child, Lesson, Report

# Existing User admin registration stays as-is; add below:

@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ("__str__", "parent", "year_group", "curriculum")
    list_filter = ("year_group", "curriculum")
    search_fields = ("first_name", "last_name", "parent__username", "parent__email")


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("subject", "student", "teacher", "start_time", "status")
    list_filter = ("status", "subject", "start_time")
    search_fields = ("subject", "student__first_name", "teacher__username")
    date_hierarchy = "start_time"


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("child", "subject", "term", "grade", "created_at")
    list_filter = ("term", "subject")
    search_fields = ("child__first_name", "subject", "term")