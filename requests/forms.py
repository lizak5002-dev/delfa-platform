from django import forms
from .models import Request


class TaxDeductionForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['child', 'program', 'comment']
        widgets = {
            'child': forms.Select(attrs={'class': 'form-select'}),
            'program': forms.Select(attrs={'class': 'form-select'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Укажите год обучения и другие детали'}),
        }
        labels = {
            'child': 'Ребёнок',
            'program': 'Программа обучения',
            'comment': 'Детали заявки (год, сумма и т.д.)',
        }

    def __init__(self, *args, **kwargs):
        parent = kwargs.pop('parent', None)
        super().__init__(*args, **kwargs)
        if parent:
            # Показываем только детей этого родителя
            self.fields['child'].queryset = parent.children.all()
            self.fields['program'].queryset = Program.objects.filter(
                contracts__student__in=parent.children.all()
            ).distinct()