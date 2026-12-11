from django.db import models


class SyncLog(models.Model):
    """Временная модель для проверки приёма данных из 1С."""
    source = models.CharField("Источник", max_length=50, default="1C")
    entity_type = models.CharField("Тип сущности", max_length=50)
    payload = models.JSONField("Полученные данные")
    received_at = models.DateTimeField("Получено", auto_now_add=True)

    class Meta:
        verbose_name = "Лог синхронизации"
        verbose_name_plural = "Логи синхронизации"

    def __str__(self):
        return f"{self.entity_type} — {self.received_at}"