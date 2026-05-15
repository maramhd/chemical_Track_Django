from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('explorer', 'Explorer'),
        ('academic', 'Academic'),
        ('manager', 'Manager'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='explorer')
    
    # حل التضارب مع auth.User
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='accounts_user_set',  # تغيير related_name
        blank=True,
        verbose_name='groups',
        help_text='The groups this user belongs to.',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='accounts_user_set',  # تغيير related_name
        blank=True,
        verbose_name='user permissions',
        help_text='Specific permissions for this user.',
    )
    
    def has_permission(self, permission_name):
        permissions = {
            'explorer': ['view_experiments', 'view_materials', 'view_alerts'],
            'academic': ['view_experiments', 'view_materials', 'view_alerts', 
                        'create_experiment', 'edit_experiment', 'request_materials'],
            'manager': ['view_experiments', 'view_materials', 'view_alerts',
                       'create_experiment', 'edit_experiment', 'delete_experiment',
                       'manage_inventory', 'approve_requests', 'manage_users',
                       'view_analytics', 'export_data', 'manage_safety_alerts'],
        }
        return permission_name in permissions.get(self.role, [])
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"