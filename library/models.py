from django.db import models
from django.conf import settings
from courses.models import Program, Module, Lesson


class Material(models.Model):
    """Учебный материал (файл), привязанный к курсу, модулю или уроку."""
    
    # Внешние ключи (FK)
    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name="materials",
        verbose_name="Курс"
    )
    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="materials",
        verbose_name="Модуль"
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="materials",
        verbose_name="Урок"
    )

    # Основные поля
    title = models.CharField("Название", max_length=255)
    file = models.FileField(
        "Файл",
        upload_to="materials/%Y/%m/",
        blank=True, # Если материал может быть ссылкой, а не файлом
        null=True
    )
    
    # Кто и когда добавил
    created_at = models.DateTimeField("Дата добавления", auto_now_add=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Автор (кто добавил)"
    )

    class Meta:
        verbose_name = "Учебный материал"
        verbose_name_plural = "Учебные материалы"
        ordering = ("-created_at",)

    def __str__(self):
        return self.title