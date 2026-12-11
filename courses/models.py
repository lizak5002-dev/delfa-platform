from django.db import models
from django.conf import settings

class Format(models.TextChoices):
    OFFLINE = "offline", "Очный"
    ONLINE = "online", "Онлайн"
    HYBRID = "hybrid", "Смешанный"

class Direction(models.Model):
    """Направление обучения (например, «Программирование», «Английский язык»)."""
    name = models.CharField("Название", max_length=200, unique=True)
    description = models.TextField("Описание", blank=True)
    one_c_id = models.CharField("ID в 1С", max_length=100, blank=True, null=True, unique=True)

    class Meta:
        verbose_name = "Направление"
        verbose_name_plural = "Направления"
        ordering = ("name",)

    def __str__(self):
        return self.name


class Program(models.Model):
    """Учебная программа (курс)."""

    class Status(models.TextChoices):
        ACTIVE = "active", "Активная"
        ARCHIVED = "archived", "Архивная"

    class AgeCategory(models.TextChoices):
        PRESCHOOL = "3-7", "3–7 лет"
        PRIMARY = "7-10", "7–10 лет"
        TEEN = "11-16", "11–16 лет"
        ADULT = "16+", "Старше 16 лет"

    name = models.CharField("Название", max_length=255)
    direction = models.ForeignKey(
        Direction,
        on_delete=models.PROTECT,
        related_name="programs",
        verbose_name="Направление",
    )
    age_category = models.CharField(
        "Возрастная категория",
        max_length=10,
        choices=AgeCategory.choices,
        blank=True,
    )
    
    description = models.TextField("Описание", blank=True)
    goals = models.TextField("Цели обучения", blank=True)
    duration = models.CharField("Продолжительность", max_length=100, blank=True)
    price = models.DecimalField("Стоимость", max_digits=10, decimal_places=2, null=True, blank=True)
    default_format = models.CharField(
        "Формат обучения по умолчанию",
        max_length=20,
        choices=Format.choices,
        default=Format.OFFLINE,
    )
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
    )
    responsible_teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="responsible_programs",
        verbose_name="Ответственный преподаватель",
    )
    one_c_id = models.CharField("ID в 1С", max_length=100, blank=True, null=True, unique=True)
    created_at = models.DateTimeField("Создана", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлена", auto_now=True)

    class Meta:
        verbose_name = "Учебная программа"
        verbose_name_plural = "Учебные программы"
        ordering = ("name",)

    def __str__(self):
        return self.name


class Module(models.Model):
    """Модуль программы."""
    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name="modules",
        verbose_name="Программа",
    )
    name = models.CharField("Название модуля", max_length=255)
    description = models.TextField("Описание", blank=True)
    order = models.PositiveIntegerField("Порядковый номер", default=0)

    class Meta:
        verbose_name = "Модуль"
        verbose_name_plural = "Модули"
        ordering = ("program", "order")

    def __str__(self):
        return f"{self.program.name} — {self.name}"


class Lesson(models.Model):
    """Урок внутри модуля."""
    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="lessons",
        verbose_name="Модуль",
    )
    name = models.CharField("Название урока", max_length=255)
    description = models.TextField("Описание урока", blank=True)
    order = models.PositiveIntegerField("Порядковый номер", default=0)

    class Meta:
        verbose_name = "Урок"
        verbose_name_plural = "Уроки"
        ordering = ("module", "order")

    def __str__(self):
        return f"{self.module.name} — {self.name}"

class Group(models.Model):
    """Учебная группа (запуск программы)."""

    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name="groups",
        verbose_name="Программа",
    )
    name = models.CharField("Название группы", max_length=100)  # Например, "ПИ-21-1"
    
    # ДАТЫ
    date_start = models.DateField("Дата начала")
    date_end = models.DateField("Дата окончания")
    
    # РАСПИСАНИЕ
    lessons_per_week = models.PositiveIntegerField("Занятий в неделю", default=2)
    days_of_week = models.CharField(
        "Дни занятий", 
        max_length=100, 
        help_text="Например: Пн, Ср"
    )
    time_start = models.TimeField("Время начала занятий")
    
    # ПАРАМЕТРЫ
    format = models.CharField(
        "Формат обучения", 
        max_length=20, 
        choices=Format.choices, 
        default=Format.OFFLINE
    )
    cabinet = models.CharField("Кабинет", max_length=50, blank=True)
    
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="teaching_groups",
        verbose_name="Преподаватель группы",
    )
    
    # АРХИВ
    is_archived = models.BooleanField("В архиве", default=False)

    class Meta:
        verbose_name = "Учебная группа"
        verbose_name_plural = "Учебные группы"
        ordering = ("-date_start",)

    def __str__(self):
        return f"{self.program.name} — {self.name} ({self.date_start})"

class TeacherProposal(models.Model):
    """Предложение преподавателя по изменению программы."""

    class Status(models.TextChoices):
        SENT = "sent", "Отправлено"
        REVIEW = "review", "На проверке"
        APPROVED = "approved", "Согласовано"
        REJECTED = "rejected", "Не согласовано"

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="teacher_proposals",
        verbose_name="Автор",
    )
    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name="proposals",
        verbose_name="Учебная программа",
    )
    subject = models.CharField("Тема", max_length=255)
    description = models.TextField("Описание")
    attachment = models.FileField(
        "Прикреплённые файлы",
        upload_to="proposals/%Y/%m/",
        blank=True,
        null=True,
    )
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.SENT,
    )
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Предложение преподавателя"
        verbose_name_plural = "Предложения преподавателей"
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.subject} ({self.program})"