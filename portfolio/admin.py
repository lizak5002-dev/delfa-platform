from django.contrib import admin
from .models import PortfolioWork


@admin.register(PortfolioWork)
class PortfolioWorkAdmin(admin.ModelAdmin):
    list_display = ("title", "student", "lesson", "created_at")
    list_filter = ("created_at",)
    search_fields = ("title", "student__user__last_name", "subject_name")
    autocomplete_fields = ("student", "lesson")
    readonly_fields = ("created_at",)