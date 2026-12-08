from django.contrib import admin
from .models import Material


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("title", "program", "module", "lesson", "author", "created_at")
    list_filter = ("program", "created_at")
    search_fields = ("title",)
    autocomplete_fields = ("program", "module", "lesson", "author")
    readonly_fields = ("created_at",)