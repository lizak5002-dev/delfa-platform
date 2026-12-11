from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Program
from contracts.models import Contract
from library.models import Material

def course_list(request):
    # Берем только активные программы
    courses = Program.objects.filter(status=Program.Status.ACTIVE)
    return render(request, "courses/course_list.html", {"courses": courses})

@login_required
def my_courses(request):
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

@login_required
def parent_courses(request):
    if not hasattr(request.user, 'parent_profile'):
        return redirect('home')
        
    parent = request.user.parent_profile
    children = parent.children.all()
    
    # Получаем все программы, на которые есть договоры у всех детей родителя
    programs = Program.objects.filter(
        contracts__student__in=children
    ).distinct()
    
    today = timezone.now().date()
    active_programs = []
    completed_programs = []
    
    for program in programs:
        # Проверяем, есть ли действующий договор по этой программе у кого-то из детей
        has_active = Contract.objects.filter(
            student__in=children, 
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