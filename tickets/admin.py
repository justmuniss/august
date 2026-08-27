from django.contrib import admin
from .models import Category,Ticket, TicketHistory

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "is_active",
        "created_at",
    )
    search_fields = ("name",)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "client",
        "operator",
        "category",
        "status",
        "priority",
        "created_at",
    )
    list_filter = (
        "status",
        "priority",
        "category",

    )
    search_fields = (
        "title",
        "description",

    )

@admin.register(TicketHistory)
class TicketHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "ticket",
        "changed_by",
        "old_status",
        "new_status",
        "created_at",
    )
    list_filter = (
        "old_status",
        "new_status",
    )