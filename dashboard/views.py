from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def landing_page(request):
    """صفحة الترحيب الرئيسية"""
    return render(request, 'landing.html')

@login_required
def select_role(request):
    """صفحة اختيار الدور"""
    return render(request, 'dashboard/select_role.html')

@login_required
def set_role(request):
    """حفظ الدور المختار"""
    if request.method == 'POST':
        role = request.POST.get('role')
        if role in ['explorer', 'academic', 'manager']:
            request.user.role = role
            request.user.save()
            messages.success(request, f'Your role has been set to {role.title()}. Welcome to ChimLink!')
            return redirect('dashboard')
    return redirect('select_role')

@login_required
def dashboard(request):
    """لوحة التحكم الرئيسية"""
    return render(request, 'dashboard/dashboard.html', {'user_role': request.user.role})