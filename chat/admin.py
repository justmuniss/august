from django.contrib import admin
from .models import Message
# Register your models here.

@admin.register(Message)
class MessagesAdmin(admin.ModelAdmin):
    list_display =(
        "id",
        "ticket",
        "sender",
        "text",
        "is_read",
        "created_at",

    )
    list_filter = (
        "is_read",
    )
    search_fields = (
        "text",
        "sender__username",
    )

