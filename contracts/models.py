from django.db import models


class Contract(models.Model):
    """Договор на обучение."""
    one_c_id = models.CharField("ID договора в 1С", max_length=100, blank=True, null=True, unique=True)
    parent_one_c_id = models.CharField("ID родителя в 1С", max_length=100, blank=True, null=True)
    name = models.CharField("Название договора", max_length=255)
    date_signed = models.DateField("Дата заключения")
    date_end = models.DateField("Дата окончания")
    
    student = models.ForeignKey(
        "users.Student",
        on_delete=models.CASCADE,
        related_name="contracts",
        verbose_name="Ученик",
    )
    
    program = models.ForeignKey(
        "courses.Program",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="contracts",
        verbose_name="Программа",
    )

    contract_file = models.FileField(
        "Файл договора", 
        upload_to="contracts/%Y/%m/", 
        blank=True, 
        null=True
    )
    agreement_file = models.FileField(
        "Дополнительное соглашение", 
        upload_to="contracts/agreements/%Y/%m/", 
        blank=True, 
        null=True
    )

    certificate_file = models.FileField("Сертификат/Диплом", upload_to="contracts/certificates/%Y/%m/", blank=True, null=True)

    tax_deduction_file = models.FileField(
        "Документ для налогового вычета",
        upload_to="contracts/tax_deduction/%Y/%m/",
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = "Договор"
        verbose_name_plural = "Договоры"
        ordering = ("-date_signed",)

    def __str__(self):
        return f"{self.name} ({self.student})"