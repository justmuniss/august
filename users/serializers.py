from django.contrib.auth import get_user_model
from rest_framework import serializers
User = get_user_model()
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField( write_only=True, min_length=6 )
    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password",
            "phone",
        ]

    def create(self, validated_data):
        password = validated_data.pop("password")

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        return user
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "phone",
            "role",
            "is_active",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "role",
            "is_active",
            "created_at",
        ]