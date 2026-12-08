from django.urls import path
from . import views

urlpatterns = [
    path('tax-deduction/', views.create_tax_deduction, name='tax_deduction_form'),
    path('tax-deduction/status/', views.tax_deduction_status, name='tax_deduction_status'),
]