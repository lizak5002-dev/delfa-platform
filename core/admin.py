from django.contrib import admin
from .models import Announcement, Appeal


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("title", "audience", "created_at")
    list_filter = ("audience", "created_at")
    search_fields = ("title", "content")
    readonly_fields = ("created_at",)


@admin.register(Appeal)
class AppealAdmin(admin.ModelAdmin):
    list_display = ("subject", "author", "category", "status", "created_at", "answered_at")
    list_filter = ("status", "category", "created_at")
    search_fields = ("subject", "text", "author__last_name")
    autocomplete_fields = ("author",)
    readonly_fields = ("created_at", "answered_at")