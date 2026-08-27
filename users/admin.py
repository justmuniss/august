from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
# Register your models here.


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'id',
        'username',
        'email',
        'role',
        'phone',
        'is_active',
        'created_at',
    )
    list_filter = (
        'role',
        'is_active',
    )
    search_fields = (
        'username',
        'email',
        'phone',
    )