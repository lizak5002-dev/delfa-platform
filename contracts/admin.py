from django.contrib import admin
from .models import Contract

# Register your models here.
@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ("name", "student", "date_signed", "date_end", "contract_file", "agreement_file", "tax_deduction_file")
    list_filter = ("date_signed", "date_end")
    search_fields = ("one_c_id", "name", "student__user__last_name")
    autocomplete_fields = ("student",)