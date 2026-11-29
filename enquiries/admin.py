from django.contrib import admin
from .models import TrialEnquiry


@admin.register(TrialEnquiry)
class TrialEnquiryAdmin(admin.ModelAdmin):
    list_display = ("parent_name", "email", "curriculum", "preferred_format", "contacted", "created_at")
    list_filter = ("curriculum", "preferred_format", "contacted", "created_at")
    search_fields = ("parent_name", "email", "student_name", "subjects")
    readonly_fields = ("created_at",)
    list_editable = ("contacted",)
    date_hierarchy = "created_at"