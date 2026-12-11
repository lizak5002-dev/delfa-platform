from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import User
from django.contrib import messages
from .forms import UserProfileForm, CustomUserCreationForm
from django.contrib.auth import login
from django.utils import timezone

# Импорты моделей
from courses.models import Group, Program
from library.models import Material
from diary.models import Grade, Attendance
from portfolio.models import PortfolioWork
from core.models import Announcement
from .forms import UserProfileForm, CustomUserCreationForm


@login_required
def home(request):
    context = {}
    
    # Если у пользователя есть профиль ученика
    if hasattr(request.user, 'student_profile'):
        student = request.user.student_profile
        
        # 1. Активные курсы (группы, где срок обучения ещё не истёк)
        # ВАЖНО: сейчас группы не связаны с учениками. Пока выводим все активные группы.
        # Позже нужно будет фильтровать: Group.objects.filter(students=student, ...)
        active_groups = Group.objects.filter(date_end__gte=timezone.now().date())
        
        # 2. Новые материалы (последние 3)
        latest_materials = Material.objects.order_by('-created_at')[:3]
        
        # 3. Реальные оценки (последние 5)
        latest_grades = Grade.objects.filter(student=student).order_by('-created_at')[:5]
        
        # 4. Реальная посещаемость
        attendance_records = Attendance.objects.filter(student=student)
        # Считаем статистику для отображения
        total_lessons = attendance_records.count()
        present_count = attendance_records.filter(status=Attendance.Status.PRESENT).count()
        
        # 5. Работы из портфолио (последние 3)
        portfolio_works = PortfolioWork.objects.filter(student=student).order_by('-created_at')[:3]
        
        # 6. Объявления для учеников и общие
        announcements = Announcement.objects.filter(
            audience__in=[Announcement.Audience.STUDENTS, Announcement.Audience.ALL]
        ).order_by('-created_at')[:5]
        
        # Передаём всё в шаблон
        context.update({
            'active_groups': active_groups,
            'latest_materials': latest_materials,
            'latest_grades': latest_grades,
            'attendance_records': attendance_records,
            'total_lessons': total_lessons,
            'present_count': present_count,
            'portfolio_works': portfolio_works,
            'announcements': announcements,
        })
    
    return render(request, "home.html", context)

# Заглушка для дневника (чтобы меню работало)
@login_required
def diary_view(request):
    return render(request, "stub.html", {"title": "Дневник", "message": "Здесь будет успеваемость (интеграция с 1С)"})

@login_required
def profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Профиль успешно обновлен!")
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)

    return render(request, 'users/profile.html', {'form': form})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Сразу авторизовываем пользователя после регистрации
            login(request, user)
            messages.success(request, "Регистрация прошла успешно! Добро пожаловать.")
            return redirect('home')
    else:
        form = CustomUserCreationForm()

    return render(request, 'registration/register.html', {'form': form})