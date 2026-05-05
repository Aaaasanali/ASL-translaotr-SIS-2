from rest_framework import serializers
from .models import Session


class SessionSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Session
        fields = ["id", "username", "started_at", "ended_at", "status", "notes"]
        read_only_fields = ["id", "started_at"]
