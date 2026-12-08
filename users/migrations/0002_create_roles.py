from django.db import migrations


def create_roles(apps, schema_editor):
    Role = apps.get_model("users", "Role")
    roles = [
        ("admin", "Системный администратор"),
        ("zavuch", "Завуч"),
        ("manager", "Менеджер"),
        ("teacher", "Преподаватель"),
        ("student", "Обучающийся"),
        ("parent", "Родитель"),
    ]
    for code, name in roles:
        Role.objects.get_or_create(code=code, defaults={"name": name})


def delete_roles(apps, schema_editor):
    Role = apps.get_model("users", "Role")
    Role.objects.filter(code__in=["admin", "zavuch", "manager", "teacher", "student", "parent"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("users", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_roles, delete_roles),
    ]