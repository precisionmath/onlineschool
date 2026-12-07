from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Profile, Child, Lesson, Report


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = "Profile"
    fk_name = "user"


class ChildInline(admin.TabularInline):
    model = Child
    fk_name = "parent"
    extra = 1
    fields = ("first_name", "last_name", "year_group", "curriculum", "student_user")
    autocomplete_fields = ["student_user"]


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = [ProfileInline, ChildInline]
    list_display = ("username", "email", "first_name", "last_name", "role", "is_staff")
    list_filter = ("role", "is_staff", "is_superuser", "is_active")
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Precision", {"fields": ("role",)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("Precision", {"fields": ("role", "email", "first_name", "last_name")}),
    )


@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ("__str__", "parent", "year_group", "curriculum", "student_user")
    list_filter = ("year_group", "curriculum")
    search_fields = ("first_name", "last_name", "parent__username", "parent__email")
    autocomplete_fields = ["student_user"]


class LessonInline(admin.TabularInline):
    model = Lesson
    fk_name = "student"
    extra = 1
    fields = ("teacher", "subject", "start_time", "duration_minutes", "zoom_link", "status")


# Attach the Lesson inline to the Child admin registered above
ChildAdmin.inlines = [LessonInline]


class LessonAdminForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = "__all__"
        widgets = {
            "start_time": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    form = LessonAdminForm
    list_display = ("subject", "student", "teacher", "start_time", "status")
    list_filter = ("status", "subject", "start_time")
    search_fields = ("subject", "student__first_name", "teacher__username")
    date_hierarchy = "start_time"
    autocomplete_fields = ["teacher", "student"]


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("child", "subject", "term", "grade", "created_at")
    list_filter = ("term", "subject")
    search_fields = ("child__first_name", "subject", "term")
    autocomplete_fields = ["child"]
