from django.contrib import admin
from .models import Direction, Program, Module, Lesson, Group, TeacherProposal


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 1


@admin.register(Direction)
class DirectionAdmin(admin.ModelAdmin):
    list_display = ("name", "one_c_id")
    search_fields = ("name", "one_c_id")


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "direction", "age_category", "status", "responsible_teacher", "duration")
    list_filter = ("age_category", "status", "direction")
    search_fields = ("name", "one_c_id")
    autocomplete_fields = ("responsible_teacher",)
    inlines = [ModuleInline]


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ("name", "program", "order")
    list_filter = ("program",)
    search_fields = ("name",)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("name", "module", "order")
    list_filter = ("module__program",)
    search_fields = ("name",)

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ("name", "program", "teacher", "date_start", "date_end", "format")
    list_filter = ("format", "is_archived", "date_start")
    search_fields = ("name", "program__name", "teacher__last_name")
    autocomplete_fields = ("program", "teacher")

admin.register(TeacherProposal)
class TeacherProposalAdmin(admin.ModelAdmin):
    list_display = ("subject", "author", "program", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("subject", "author__last_name", "program__name")
    autocomplete_fields = ("author", "program")
    readonly_fields = ("created_at",)