from django.conf import settings
from django.db import models


class Child(models.Model):
    parent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="children",
        limit_choices_to={"role": "parent"},
    )
    student_user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="child_profile",
        limit_choices_to={"role": "student"},
        help_text="Optional login account for the student. Create a User with role=student and link it here.",
    )
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80, blank=True)
    year_group = models.CharField(
        max_length=40,
        help_text="e.g. Year 10, IGCSE2, IB1",
    )
    curriculum = models.CharField(
        max_length=40,
        help_text="e.g. Cambridge IGCSE, IB Diploma",
    )
    subjects = models.CharField(
        max_length=200,
        blank=True,
        help_text="Comma-separated",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["first_name"]
        verbose_name_plural = "Children"

    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip() or self.first_name