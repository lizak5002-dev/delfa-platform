from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Contract

@login_required
def documents_view(request):
    contracts = Contract.objects.none()

    # Если пользователь - Родитель, он видит документы всех своих детей
    if hasattr(request.user, 'parent_profile'):
        children = request.user.parent_profile.children.all()
        contracts = Contract.objects.filter(student__in=children)
    
    # Если пользователь - Обучающийся, он видит только свои документы
    elif hasattr(request.user, 'student_profile'):
        contracts = Contract.objects.filter(student=request.user.student_profile)

    # Сортируем по дате заключения (сначала новые)
    contracts = contracts.order_by('-date_signed')

    return render(request, 'contracts/documents.html', {'contracts': contracts})