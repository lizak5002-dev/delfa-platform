from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import User, Role, UserRole, Student, Parent

User = get_user_model()

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['last_name', 'first_name', 'middle_name', 'phone', 'email']
        widgets = {
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'middle_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+7 (999) 000-00-00'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'last_name': 'Фамилия',
            'first_name': 'Имя',
            'middle_name': 'Отчество',
            'phone': 'Телефон',
            'email': 'Электронная почта',
        }

class CustomUserCreationForm(UserCreationForm):
    ROLE_CHOICES = (
        ('student', 'Я обучающийся'),
        ('parent', 'Я родитель'),
    )
    role_choice = forms.ChoiceField(
        choices=ROLE_CHOICES, 
        label="Кто вы?",
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'last_name', 'first_name', 'middle_name', 'email', 'phone')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'middle_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем bootstrap-классы для полей пароля (они создаются автоматически)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})

    def save(self, commit=True):
        user = super().save(commit=False)
        # Автоматически генерируем username из email, если нужно (опционально)
        if commit:
            user.save()
            
            # 1. Назначаем роль
            role_code = self.cleaned_data['role_choice']
            role = Role.objects.get(code=role_code)
            UserRole.objects.create(user=user, role=role)
            
            # 2. Создаем профиль (ученика или родителя)
            if role_code == 'student':
                Student.objects.create(user=user)
            elif role_code == 'parent':
                Parent.objects.create(user=user)
                
        return user