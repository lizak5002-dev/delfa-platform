from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Program
from contracts.models import Contract
from library.models import Material

# 1. Библиотека курсов (для всех)
def course_list(request):
    # Берем только активные программы
    courses = Program.objects.filter(status=Program.Status.ACTIVE)
    return render(request, "courses/course_list.html", {"courses": courses})


# 2. Мои курсы (только для авторизованных учеников)
@login_required
def my_courses(request):
    # Проверяем, что пользователь - ученик
    if not hasattr(request.user, 'student_profile'):
        return redirect('home')
        
    student = request.user.student_profile
    
    # Получаем все договоры ученика и достаем из них уникальные программы
    programs = Program.objects.filter(
        contracts__student=student
    ).distinct()
    
    today = timezone.now().date()
    active_programs = []
    completed_programs = []
    
    for program in programs:
        has_active = Contract.objects.filter(
            student=student, 
            program=program, 
            date_end__gte=today
        ).exists()
        
        if has_active:
            active_programs.append(program)
        else:
            completed_programs.append(program)

    # Собираем материалы для этих программ
    materials = Material.objects.filter(program__in=programs)

    context = {
        'active_programs': active_programs,
        'completed_programs': completed_programs,
        'materials': materials,
    }
    
    return render(request, 'courses/my_courses.html', context)