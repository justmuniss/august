from rest_framework import serializers
from .models import Category,Ticket, TicketHistory

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            'id',
            'name',
            'description',
            'is_active',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
        ]

class TicketHistorySerializer(serializers.ModelSerializer):
    changed_by = serializers.StringRelatedField()
    class Meta:
        model = TicketHistory
        fields = [
            'id',
            'ticket',
            'changed_by',
            'old_status',
            'new_status',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'changed_by',
            'created_at',
        ]

class TicketSerializer(serializers.ModelSerializer):
    client = serializers.StringRelatedField(
        read_only=True
    )
    operator = serializers.StringRelatedField(
        read_only=True
    )
    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )
    class Meta:
        model = Ticket
        fields = [
            "id",
            "title",
            "description",
            "client",
            "operator",
            "category",
            "category_name",
            "status",
            "priority",
            "created_at",
            "updated_at",
            "resolved_at",
        ]
        read_only_fields = [
            "id",
            "client",
            "operator",
            "created_at",
            "updated_at",
            "resolved_at",
        ]

    def validate(self, attrs):
        request = self.context.get("request")
        if not request:
            return attrs
        if request.user.role == "client":
            if "status" in attrs:
                raise serializers.ValidationError({
                    "status": (
                        "Client cannot change ticket status."
                    )
                })
            if "operator" in attrs:
                raise serializers.ValidationError({
                    "operator": (
                        "Client cannot change operator."
                    )
                })
        return attrs