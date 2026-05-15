from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('select-role/', views.select_role, name='select_role'),
    path('set-role/', views.set_role, name='set_role'),
]