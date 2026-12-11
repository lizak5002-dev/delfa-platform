# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.Model):
    """Справочник ролей: admin, zavuch, manager, teacher, student, parent."""
    code = models.CharField(max_length=50, unique=True)   # 'student', 'parent', ...
    name = models.CharField(max_length=100)                # 'Обучающийся', 'Родитель', ...

    class Meta:
        verbose_name = "Роль"
        verbose_name_plural = "Роли"

    def __str__(self):
        return self.name


class User(AbstractUser):
    middle_name = models.CharField("Отчество", max_length=150, blank=True)
    phone = models.CharField("Телефон", max_length=20, blank=True)
    one_c_id = models.CharField("ID в 1С", max_length=100, blank=True, null=True, unique=True)
    roles = models.ManyToManyField(Role, through="UserRole", related_name="users", blank=True)
    
    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.get_full_name() or self.username


class UserRole(models.Model):
    """Связь пользователя и роли (у одного пользователя может быть несколько ролей)."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_roles")
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="role_users")

    class Meta:
        unique_together = ("user", "role")
        verbose_name = "Роль пользователя"
        verbose_name_plural = "Роли пользователей"

class Student(models.Model):
    """Профиль обучающегося."""
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student_profile",
        verbose_name="Учётная запись",
    )
    birth_date = models.DateField("Дата рождения", null=True, blank=True)

    class Meta:
        verbose_name = "Обучающийся"
        verbose_name_plural = "Обучающиеся"

    def __str__(self):
        return self.user.get_full_name() or self.user.username

    @property
    def current_contracts(self):
        """Действующие договоры"""
        from django.utils import timezone
        today = timezone.now().date()
        return self.contracts.filter(date_end__gte=today)

    @property
    def study_status(self):
        """'учится', если есть действующий договор, иначе 'завершил'."""
        return "учится" if self.current_contracts.exists() else "завершил"

    @property
    def learning_history(self):
        """Все договоры, отсортированные по дате начала."""
        return self.contracts.order_by("-date_start")


class Parent(models.Model):
    """Профиль родителя."""
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="parent_profile",
        verbose_name="Учётная запись",
    )
    birth_date = models.DateField("Дата рождения", null=True, blank=True)
    children = models.ManyToManyField(
        Student,
        related_name="parents",
        blank=True,
        verbose_name="Дети",
    )

    class Meta:
        verbose_name = "Родитель"
        verbose_name_plural = "Родители"

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Employee(models.Model):
    """Профиль сотрудника: преподаватель, завуч, менеджер."""

    class Status(models.TextChoices):
        WORKING = "working", "Работает"
        VACATION = "vacation", "В отпуске"
        SICK_LEAVE = "sick_leave", "На больничном"
        DISMISSED = "dismissed", "Уволен"

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="employee_profile",
        verbose_name="Учётная запись",
    )
    birth_date = models.DateField("Дата рождения", null=True, blank=True)
    position = models.CharField("Должность", max_length=150, blank=True)
    experience_years = models.PositiveIntegerField("Стаж, лет", default=0)
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.WORKING,
    )
    hired_at = models.DateField("Дата приёма", null=True, blank=True)

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} — {self.position or 'должность не указана'}"