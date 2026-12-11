from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import TaxDeductionForm
from .models import Request


@login_required
def create_tax_deduction(request):
    if not hasattr(request.user, 'parent_profile'):
        messages.error(request, "Раздел доступен только родителям.")
        return redirect('home')

    parent = request.user.parent_profile

    if request.method == 'POST':
        form = TaxDeductionForm(request.POST, parent=parent)
        if form.is_valid():
            req = form.save(commit=False)
            req.parent = request.user
            req.type = Request.Type.TAX_DEDUCTION
            req.status = Request.Status.NEW  # или SENT, если сразу отправляем
            req.save()
            # Здесь потом добавите отправку в Bitrix24 или уведомление сотруднику
            messages.success(request, "Заявка на налоговый вычет отправлена. Ожидайте обработки.")
            return redirect('tax_deduction_status')
    else:
        form = TaxDeductionForm(parent=parent)

    return render(request, 'requests/tax_deduction_form.html', {'form': form})

@login_required
def tax_deduction_status(request):
    if not hasattr(request.user, 'parent_profile'):
        return redirect('home')

    requests = Request.objects.filter(
        parent=request.user,
        type=Request.Type.TAX_DEDUCTION
    ).order_by('-created_at')

    return render(request, 'requests/tax_deduction_status.html', {'requests': requests})