from django.db.models import Q
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action

from .filters import TicketFilter
from .models import Category, Ticket, TicketHistory
from .serializers import (
    CategorySerializer,
    TicketSerializer,
)
from .permissions import (
    IsAdmin,
    IsTicketOwner,
    IsAdminOrAssignedOperator,
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    def get_permissions(self):
        if self.action == "list" or self.action == "retrieve":
            return [IsAuthenticated()]
        return [IsAdmin()]
class TicketViewSet(viewsets.ModelViewSet):
    serializer_class = TicketSerializer


    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]
    filter_class = TicketFilter
    search_fields = [
        'title',
        'description',
    ]
    ordering_fields = [
        'created_at',
        'updated_at',
        'priority',
    ]
    ordering = ['-created_at']



    def get_permissions(self):
        if self.action == "list":
            return [IsAuthenticated()]
        if self.action == "create":
            return [IsAuthenticated()]
        if self.action == "retrieve":
            return [IsAuthenticated()]
        if self.action in ["update", "partial_update"]:
            return [
                IsAuthenticated(),
                IsTicketOwner()
            ]
        if self.action == "destroy":
            return [
                IsAuthenticated(),
                IsAdminOrAssignedOperator()
            ]
        return [IsAuthenticated()]
    def get_queryset(self):
        user = self.request.user
        queryset = Ticket.objects.select_related(
            "client",
            "operator",
            "category",
        )
        if user.role == "client":
            return queryset.filter(
                client=user
            )
        if user.role == "operator":
            return queryset.filter(
                operator=user
            )
        if user.role == "admin":
            return queryset
        return queryset.none()
    def perform_create(self, serializer):
        serializer.save(
            client=self.request.user,
            status=Ticket.Status.NEW
        )
    def perform_update(self, serializer):
        ticket = self.get_object()
        old_status = ticket.status
        updated_ticket = serializer.save()
        new_status = updated_ticket.status
        if old_status != new_status:
            TicketHistory.objects.create(
                ticket=updated_ticket,
                changed_by=self.request.user,
                old_status=old_status,
                new_status=new_status,
            )
            if new_status == Ticket.Status.RESOLVED:
                updated_ticket.resolved_at = timezone.now()
                updated_ticket.save(
                    update_fields=["resolved_at"]
                )
    @action(
        detail=True,
        methods=["post"],
        permission_classes=[
            IsAuthenticated,
            IsAdminOrAssignedOperator
        ]
    )
    def resolve(self, request, pk=None):
        ticket = self.get_object()
        old_status = ticket.status
        ticket.status = Ticket.Status.RESOLVED
        ticket.resolved_at = timezone.now()
        ticket.save()
        TicketHistory.objects.create(
            ticket=ticket,
            changed_by=request.user,
            old_status=old_status,
            new_status=Ticket.Status.RESOLVED,
        )
        return Response(
            TicketSerializer(
                ticket,
                context={"request": request}
            ).data
        )