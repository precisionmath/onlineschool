from django.db import models


class TrialEnquiry(models.Model):
    class Curriculum(models.TextChoices):
        CHECKPOINT = "checkpoint", "Cambridge Checkpoint"
        IGCSE = "igcse", "Cambridge / Edexcel IGCSE"
        A_LEVEL = "a_level", "A Level"
        IB = "ib", "IB Diploma"
        HOMESCHOOL = "homeschool", "Homeschool programme"
        OTHER = "other", "Other / not sure"

    class Format(models.TextChoices):
        ONE_TO_ONE = "1to1", "1:1 private tuition"
        SMALL_GROUP = "group", "Small group (3–5 students)"
        EITHER = "either", "Either — advise me"

    # Contact
    parent_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    country = models.CharField(max_length=80, blank=True)

    # Student
    student_name = models.CharField(max_length=120, blank=True)
    student_year = models.CharField(
        max_length=40, blank=True,
        help_text="e.g. Year 10, IB1, Grade 9",
    )

    # What they want
    curriculum = models.CharField(
        max_length=20, choices=Curriculum.choices, default=Curriculum.OTHER,
    )
    subjects = models.CharField(
        max_length=200,
        help_text="Comma-separated, e.g. Maths, Physics",
    )
    preferred_format = models.CharField(
        max_length=10, choices=Format.choices, default=Format.EITHER,
    )
    message = models.TextField(
        blank=True,
        help_text="Anything else we should know — target grades, timing, learning needs.",
    )

    # Housekeeping
    created_at = models.DateTimeField(auto_now_add=True)
    contacted = models.BooleanField(
        default=False,
        help_text="Tick once you've replied to this enquiry.",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Trial enquiry"
        verbose_name_plural = "Trial enquiries"

    def __str__(self):
        return f"{self.parent_name} — {self.get_curriculum_display()}"

    handled_by = models.ForeignKey(
    "accounts.User",
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="enquiries_handled",
    limit_choices_to={"role": "teacher"},
)