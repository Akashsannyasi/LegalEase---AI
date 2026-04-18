from django.db import models
from django.conf import settings


class Folder(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="folders",
    )
    name = models.CharField(max_length=100)
    emoji = models.CharField(max_length=10, default="📁")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.user}"


class Analysis(models.Model):
    RISK = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="analyses",
    )

    folder = models.ForeignKey(
        Folder,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
    )

    #  ye add  (important for file tracking)
    file = models.FileField(upload_to="uploads/", null=True, blank=True)

    filename = models.CharField(max_length=255, blank=True)
    summary = models.TextField()
    risk_level = models.CharField(max_length=10, choices=RISK)
    risk_score = models.IntegerField(default=0)
    result_json = models.JSONField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.filename} — {self.risk_level}"