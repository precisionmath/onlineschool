from django.db import models


class Report(models.Model):
    child = models.ForeignKey(
        "accounts.Child",
        on_delete=models.CASCADE,
        related_name="reports",
    )
    term = models.CharField(max_length=40, help_text="e.g. Autumn 2026")
    subject = models.CharField(max_length=80)
    grade = models.CharField(max_length=20, blank=True)
    summary = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.child} — {self.subject} ({self.term})"