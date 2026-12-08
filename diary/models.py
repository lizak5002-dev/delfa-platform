from django.db import models
from django.conf import settings
from courses.models import Lesson


class Grade(models.Model):
    """Оценка ученика за урок."""
    student = models.ForeignKey(
        "users.Student",
        on_delete=models.CASCADE,
        related_name="grades",
        verbose_name="Ученик",
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="grades",
        verbose_name="Урок",
    )
    value = models.PositiveSmallIntegerField(
        "Оценка",
        choices=[(2, "2"), (3, "3"), (4, "4"), (5, "5")],
    )
    created_at = models.DateTimeField("Дата выставления", auto_now_add=True)

    class Meta:
        verbose_name = "Оценка"
        verbose_name_plural = "Оценки"
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.student} — {self.value} ({self.lesson})"


class Attendance(models.Model):
    """Посещаемость занятия."""

    class Status(models.TextChoices):
        PRESENT = "present", "Присутствовал"
        ABSENT_DISRESPECT = "absent_disrespect", "Отсутствовал (неуваж. причина)"
        ABSENT_RESPECT = "absent_respect", "Отсутствовал (уваж. причина)"

    student = models.ForeignKey(
        "users.Student",
        on_delete=models.CASCADE,
        related_name="attendance",
        verbose_name="Ученик",
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="attendance",
        verbose_name="Урок",
    )
    status = models.CharField(
        "Статус посещения",
        max_length=20,
        choices=Status.choices,
        default=Status.PRESENT,
    )
    teacher_comment = models.TextField("Комментарий преподавателя", blank=True)
    one_c_id = models.CharField(
        "ID в 1С", max_length=100, blank=True, null=True, unique=True
    )

    class Meta:
        verbose_name = "Посещение"
        verbose_name_plural = "Посещения"
        ordering = ("-lesson__module__program__name",)

    def __str__(self):
        return f"{self.student} — {self.get_status_display()}"