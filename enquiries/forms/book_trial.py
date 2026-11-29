from django import forms
from ..models import TrialEnquiry


class TrialEnquiryForm(forms.ModelForm):
    class Meta:
        model = TrialEnquiry
        fields = [
            "parent_name",
            "email",
            "phone",
            "country",
            "student_name",
            "student_year",
            "curriculum",
            "subjects",
            "preferred_format",
            "message",
        ]
        widgets = {
            "parent_name": forms.TextInput(attrs={"placeholder": "Your full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "Optional"}),
            "country": forms.TextInput(attrs={"placeholder": "e.g. Kenya, UAE, UK"}),
            "student_name": forms.TextInput(attrs={"placeholder": "Optional"}),
            "student_year": forms.TextInput(attrs={"placeholder": "e.g. Year 10, IB1"}),
            "subjects": forms.TextInput(attrs={"placeholder": "e.g. Maths, Physics, Chemistry"}),
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": "Optional"}),
        }

    def clean_subjects(self):
        subjects = self.cleaned_data["subjects"].strip()
        if not subjects:
            raise forms.ValidationError("Please list at least one subject.")
        return subjects
