from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Role, UserRole, Student, Parent, Employee


class UserRoleInline(admin.TabularInline):
    """Позволяет назначать роли прямо в карточке пользователя."""
    model = UserRole
    extra = 1
    autocomplete_fields = ("role",)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "last_name",
        "first_name",
        "middle_name",
        "email",
        "phone",
        "is_staff",
        "is_active",
    )
    search_fields = ("username", "last_name", "first_name", "email", "phone")
    list_filter = ("is_staff", "is_active")

    fieldsets = UserAdmin.fieldsets + (
        (
            "Дополнительно",
            {
                "fields": (
                    "middle_name",
                    "phone",
                    "one_c_id",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Дополнительно",
            {
                "fields": (
                    "middle_name",
                    "phone",
                    "one_c_id",
                )
            },
        ),
    )

    inlines = [UserRoleInline]


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("code", "name")
    search_fields = ("code", "name")
    ordering = ("code",)


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ("user", "role")
    list_filter = ("role",)
    search_fields = ("user__username", "user__last_name", "role__name")
    autocomplete_fields = ("user", "role")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("user", "birth_date")
    search_fields = (
        "user__last_name",
        "user__first_name",
        "user__email",
        "user__one_c_id",
    )
    list_filter = ("birth_date",)
    autocomplete_fields = ("user",)

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ("user", "birth_date")
    search_fields = (
        "user__last_name",
        "user__first_name",
        "user__email",
        "user__one_c_id",
    )
    autocomplete_fields = ("user",)
    filter_horizontal = ("children",)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("user", "birth_date", "position", "experience_years", "status", "hired_at")
    list_filter = ("status", "position")
    search_fields = (
        "user__last_name", 
        "user__first_name", 
        "user__email", 
        "user__one_c_id",
    )
    autocomplete_fields = ("user",)
    