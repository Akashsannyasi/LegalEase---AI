# from django.db import models
# Class home(models.Model):
#  home_icon = models.CharField(max_length=100)
# home_title = models.CharField(max_length=50)
# home_file = models.FileField(upload_to='uploads/')

# Create your models here.

from django.db import models
from django.conf import settings


# Table 2: Folder
class Folder(models.Model):
    # Har folder ek user ka hoga
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,  # User delete → folders bhi delete
        related_name="folders",
    )
    name = models.CharField(max_length=100)
    emoji = models.CharField(max_length=10, default="📁")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.user.email}"


# Table 3: Analysis
class Analysis(models.Model):
    # Risk level choices
    RISK = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="analyses"
    )
    folder = models.ForeignKey(
        Folder, null=True, blank=True, on_delete=models.SET_NULL  # Folder optional hai
    )
    filename = models.CharField(max_length=255, blank=True)
    summary = models.TextField()
    risk_level = models.CharField(max_length=10, choices=RISK)
    risk_score = models.IntegerField(default=0)
    result_json = models.JSONField()  # Poora AI result
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]  # Latest pehle

    def __str__(self):
        return f"{self.filename} — {self.risk_level}"
