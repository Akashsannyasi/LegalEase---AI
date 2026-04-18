from django.contrib import admin
from .models import Folder, Analysis


@admin.register(Folder)
class FolderAdmin(admin.ModelAdmin):
    list_display = ["name", "user", "created_at"]


@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):
    list_display = ["filename", "user", "risk_level", "created_at"]