from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .models import User

@login_required
def set_role(request):
    if request.method == 'POST':
        role = request.POST.get('role')
        if role in ['explorer', 'academic', 'manager']:
            request.user.role = role
            request.user.save()
            return redirect('dashboard')  # الصفحة الرئيسية بعد اختيار الدور
    return redirect('select_role')