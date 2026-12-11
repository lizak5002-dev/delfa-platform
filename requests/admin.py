from django.contrib import admin
from .models import Request


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("type", "parent", "child", "program", "status", "created_at")
    list_filter = ("type", "status", "created_at")
    search_fields = ("parent__last_name", "parent__first_name", "comment")
    autocomplete_fields = ("parent", "child", "program")
    readonly_fields = ("bitrix_deal_id", "bitrix_error", "created_at", "sent_at")