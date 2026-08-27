from django.db import models
from django.conf import settings
# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=255,unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name



class Ticket(models.Model):

    class Status(models.TextChoices):
        NEW = 'NEW','new'
        IN_PROGRESS = 'IN_PROGRESS','in progress'
        RESOLVED = 'RESOLVED','resolved'
        CLOSED = 'CLOSED','closed'

    class Priority(models.TextChoices):
        LOW = 'LOW','low'
        MEDIUM = 'MEDIUM','medium'
        HIGH = 'HIGH','high'
        URGENT = 'URGENT','urgent'

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    client = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='client_tickets')
    operator = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True,related_name='assigned_tickets')
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='tickets')
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.NEW)
    priority = models.CharField(max_length=20,choices=Priority.choices,default=Priority.MEDIUM)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    def __str__(self):
        return self.title

class TicketHistory(models.Model):
    ticket = models.ForeignKey(Ticket,on_delete=models.CASCADE,related_name='history')
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='ticket_changes')
    old_status=models.CharField(max_length=20)
    new_status=models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return (
            f"{self.ticket.title}:"
            f"{self.old_status} -> {self.new_status}"
        )