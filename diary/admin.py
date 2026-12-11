from django.contrib import admin
from .models import Grade, Attendance


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("student", "lesson", "value", "created_at")
    list_filter = ("value", "created_at")
    search_fields = ("student__user__last_name", "lesson__name")
    autocomplete_fields = ("student", "lesson")


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("student", "lesson", "status", "teacher_comment")
    list_filter = ("status",)
    search_fields = ("student__user__last_name", "lesson__name", "one_c_id")
    autocomplete_fields = ("student", "lesson")
    readonly_fields = ("one_c_id",)