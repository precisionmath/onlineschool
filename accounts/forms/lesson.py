from django import forms
from ..models import Lesson


class LessonCreateForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ["student", "subject", "start_time", "duration_minutes", "zoom_link", "status"]
        widgets = {
            "start_time": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }


class LessonEditForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ["subject", "start_time", "duration_minutes", "zoom_link", "status", "class_summary", "homework"]
        widgets = {
            "start_time": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "class_summary": forms.Textarea(attrs={"rows": 5}),
            "homework": forms.Textarea(attrs={"rows": 4}),
        }
