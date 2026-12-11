from django.db import models
from django.conf import settings


class Announcement(models.Model):
    """Новость/объявление для пользователей."""

    class Audience(models.TextChoices):
        TEACHERS = "teachers", "Преподаватели"
        PARENTS = "parents", "Родители"
        STUDENTS = "students", "Обучающиеся"
        ALL = "all", "Все пользователи"

    title = models.CharField("Название", max_length=255)
    content = models.TextField("Содержание объявления")
    attachment = models.FileField(
        "Прикреплённые файлы",
        upload_to="announcements/%Y/%m/",
        blank=True,
        null=True,
    )
    audience = models.CharField(
        "Аудитория",
        max_length=20,
        choices=Audience.choices,
        default=Audience.ALL,
    )
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Объявление"
        verbose_name_plural = "Объявления"
        ordering = ("-created_at",)

    def __str__(self):
        return self.title


class Appeal(models.Model):
    """Обращение родителя или сотрудника."""

    class Status(models.TextChoices):
        NEW = "new", "Новое"
        IN_PROGRESS = "in_progress", "В обработке"
        ANSWERED = "answered", "Отвечено"
        CLOSED = "closed", "Закрыто"

    class Category(models.TextChoices):
        EDUCATION = "education", "Вопросы по обучению"
        SCHEDULE = "schedule", "Расписание"
        PAYMENT = "payment", "Оплата"
        DOCUMENTS = "documents", "Документы"
        TEACHER = "teacher", "Преподаватель"
        TECH = "tech", "Технические вопросы"
        OTHER = "other", "Другое"

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="appeals",
        verbose_name="Автор",
    )
    subject = models.CharField("Тема", max_length=255)
    text = models.TextField("Текст обращения")
    attachment = models.FileField(
        "Прикреплённые файлы",
        upload_to="appeals/%Y/%m/",
        blank=True,
        null=True,
    )
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    category = models.CharField(
        "Категория", max_length=20, choices=Category.choices, default=Category.OTHER
    )
    answer = models.TextField("Ответ", blank=True)
    answered_at = models.DateTimeField("Дата ответа", null=True, blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Обращение"
        verbose_name_plural = "Обращения"
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.subject} — {self.author}"