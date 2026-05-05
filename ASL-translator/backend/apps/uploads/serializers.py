from rest_framework import serializers
from .models import UploadImage


class UploadImageSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = UploadImage
        fields = ["id", "username", "image", "label", "confidence", "created_at"]
        read_only_fields = ["id", "username", "created_at"]
