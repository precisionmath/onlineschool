from django.conf import settings
from django.db import models


class Lesson(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Scheduled"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="lessons_taught",
        limit_choices_to={"role": "teacher"},
    )
    student = models.ForeignKey(
        "accounts.Child",
        on_delete=models.CASCADE,
        related_name="lessons",
    )
    subject = models.CharField(max_length=80)
    start_time = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=60)
    zoom_link = models.URLField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SCHEDULED,
    )
    class_summary = models.TextField(
        blank=True,
        help_text="What was covered in this lesson. Visible to the parent.",
    )
    homework = models.TextField(
        blank=True,
        help_text="Homework or tasks set for next time. Visible to the parent.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["start_time"]

    def __str__(self):
        return f"{self.subject} — {self.student} @ {self.start_time:%Y-%m-%d %H:%M}"