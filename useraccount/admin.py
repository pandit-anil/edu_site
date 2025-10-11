from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username',  'name', 'phone_num', 'is_active', 'is_staff')
    list_filter = ('is_staff', 'is_active', 'groups')

    fieldsets = (
        ('Personal Info', {
            'fields': ('username', 'name', 'phone_num')
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined'),
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'name', 'email', 'phone_num', 'password1', 'password2', 'is_active', 'groups', 'user_permissions'),
        }),
    )

    search_fields = ('username', 'name', 'email', 'phone_num')
    ordering = ('username',)
