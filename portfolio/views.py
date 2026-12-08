from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import PortfolioWork
from .forms import PortfolioWorkForm

@login_required
def portfolio_list(request):
    # Проверяем, что пользователь - ученик
    if not hasattr(request.user, 'student_profile'):
        messages.error(request, "Раздел доступен только обучающимся.")
        return redirect('home')
    
    student = request.user.student_profile
    works = PortfolioWork.objects.filter(student=student).order_by('-created_at')
    
    return render(request, 'portfolio/portfolio_list.html', {'works': works})


@login_required
def add_portfolio_work(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect('home')
        
    student = request.user.student_profile

    if request.method == 'POST':
        # Передаем student в форму
        form = PortfolioWorkForm(request.POST, request.FILES, student=student)
        if form.is_valid():
            work = form.save(commit=False)
            work.student = student
            work.save()
            messages.success(request, "Работа успешно добавлена в портфолио!")
            return redirect('portfolio_list')
    else:
        # Передаем student в форму
        form = PortfolioWorkForm(student=student)
    
    return render(request, 'portfolio/add_work.html', {'form': form})