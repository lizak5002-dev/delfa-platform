from django.db import models
from django.conf import settings


class Request(models.Model):
    """Заявка от родителя, передаваемая в Bitrix24."""

    class Type(models.TextChoices):
        NEW_COURSE = "new_course", "Заявка на новый курс"
        TRIAL_LESSON = "trial_lesson", "Заявка на бесплатный пробный урок"
        VIDEO_LESSON = "video_lesson", "Заявка на бесплатный видеоурок"
        QUESTION = "question", "Обращение по вопросам обучения"
        TAX_DEDUCTION = "tax_deduction", "Заявка на налоговый вычет"

    class Status(models.TextChoices):
        NEW = "new", "Новая"
        SENT = "sent", "Отправлена в Bitrix24"
        PROCESSED = "processed", "Обработана"
        ERROR = "error", "Ошибка отправки"

    type = models.CharField("Тип заявки", max_length=20, choices=Type.choices)
    parent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="requests",
        verbose_name="Родитель",
    )
    child = models.ForeignKey(
        "users.Student",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="requests",
        verbose_name="Ребёнок",
    )
    program = models.ForeignKey(
        "courses.Program",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="requests",
        verbose_name="Программа",
    )
    comment = models.TextField("Комментарий", blank=True)
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    bitrix_deal_id = models.CharField(
        "ID сделки в Bitrix24", max_length=50, blank=True, null=True
    )
    bitrix_error = models.TextField("Ошибка в Bitrix24", blank=True, null=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    sent_at = models.DateTimeField("Дата отправки", null=True, blank=True)

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.get_type_display()} — {self.parent}"