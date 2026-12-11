from django import forms
from .models import Appeal

class AppealForm(forms.ModelForm):
    class Meta:
        model = Appeal
        fields = ['subject', 'category', 'text', 'attachment']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Кратко опишите тему'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Подробно опишите ваш вопрос'}),
            'attachment': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'subject': 'Тема обращения',
            'category': 'Категория',
            'text': 'Текст обращения',
            'attachment': 'Прикрепить файл (необязательно)',
        }