from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'admin'
        )

class IsOperator(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'operator'
        )

class IsTicketOwner(BasePermission):
    def has_permission(self, request, view, obj):
        return (
            request.user.is_authenticated
            and obj.client==request.user
        )

class IsAdminOrAssignedOperator(BasePermission):
    def has_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False
        if request.user.role == 'admin':
            return True
        if request.user.role == 'operator':
            return obj.operator == request.user
        return False