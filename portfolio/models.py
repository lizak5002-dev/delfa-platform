from django.db import models
from courses.models import Lesson, Program


class PortfolioWork(models.Model):
    """Работа ученика для портфолио."""
    student = models.ForeignKey(
        "users.Student",
        on_delete=models.CASCADE,
        related_name="portfolio_works",
        verbose_name="Ученик",
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="portfolio_works",
        verbose_name="Урок",
    )

    program = models.ForeignKey(
        Program,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="portfolio_works",
        verbose_name="Учебный курс",
    )
    title = models.CharField("Название работы", max_length=255)
    description = models.TextField("Описание", blank=True)
    image_or_video = models.FileField(
        "Изображение или видео",
        upload_to="portfolio/%Y/%m/",
        blank=True,
        null=True,
    )
    created_at = models.DateTimeField("Дата добавления", auto_now_add=True)

    class Meta:
        verbose_name = "Работа ученика"
        verbose_name_plural = "Работы учеников"
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.title} — {self.student}"