from django.shortcuts import render, redirect,  get_object_or_404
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

@login_required
def edit_portfolio_work(request, pk):
    if not hasattr(request.user, 'student_profile'):
        return redirect('home')
        
    student = request.user.student_profile
    
    # Берем работу по ID, но только если она принадлежит текущему ученику
    work = get_object_or_404(PortfolioWork, pk=pk, student=student)
    
    if request.method == 'POST':
        # Передаем в форму существующую работу (instance=work) и файлы (request.FILES)
        form = PortfolioWorkForm(request.POST, request.FILES, instance=work, student=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Работа успешно обновлена!")
            return redirect('portfolio_list')
    else:
        # Если это GET-запрос, показываем форму с текущими данными
        form = PortfolioWorkForm(instance=work, student=student)
        
    return render(request, 'portfolio/edit_work.html', {'form': form, 'work': work})

@login_required
def delete_portfolio_work(request, pk):
    if not hasattr(request.user, 'student_profile'):
        return redirect('home')
        
    student = request.user.student_profile
    work = get_object_or_404(PortfolioWork, pk=pk, student=student)
    
    if request.method == 'POST':
        work.delete()
        messages.success(request, "Работа успешно удалена из портфолио.")
        return redirect('portfolio_list')
        
    return render(request, 'portfolio/delete_work.html', {'work': work})