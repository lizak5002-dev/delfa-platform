from django import forms
from .models import PortfolioWork
from courses.models import Program
from django.utils import timezone

class PortfolioWorkForm(forms.ModelForm):
    class Meta:
        model = PortfolioWork
        fields = ['title', 'program', 'description', 'image_or_video', 'lesson']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'program': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'image_or_video': forms.FileInput(attrs={'class': 'form-control'}),
            'lesson': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'title': 'Название работы',
            'program': 'Учебный курс',
            'description': 'Описание',
            'image_or_video': 'Файл (фото/видео)',
            'lesson': 'Связанный урок (необязательно)',
        }

    def __init__(self, *args, **kwargs):
        # Извлекаем ученика, которого передали из view
        student = kwargs.pop('student', None)
        super().__init__(*args, **kwargs)
        
        if student:
            # Фильтруем курсы: берем программы из договоров этого ученика,
            # у которых дата окончания еще не наступила.
            # Если нужно разрешить добавлять работы и к завершенным курсам, 
            # уберите фильтр date_end__gte=timezone.now().date()
            available_programs = Program.objects.filter(
                contracts__student=student,
                contracts__date_end__gte=timezone.now().date()
            ).distinct()
            
            self.fields['program'].queryset = available_programs