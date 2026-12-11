from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Appeal
from .forms import AppealForm

@login_required
def appeal_list(request):
    # Показываем только обращения текущего пользователя
    appeals = Appeal.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'core/appeal_list.html', {'appeals': appeals})

@login_required
def create_appeal(request):
    if request.method == 'POST':
        form = AppealForm(request.POST, request.FILES)
        if form.is_valid():
            appeal = form.save(commit=False)
            appeal.author = request.user 
            appeal.status = Appeal.Status.NEW
            appeal.save()
            messages.success(request, "Обращение успешно отправлено! Ожидайте ответа.")
            return redirect('appeal_list')
    else:
        form = AppealForm()
    
    return render(request, 'core/create_appeal.html', {'form': form})