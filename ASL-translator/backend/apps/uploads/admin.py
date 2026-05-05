from django.contrib import admin
from .models import UploadImage


@admin.register(UploadImage)
class UploadImageAdmin(admin.ModelAdmin):
    list_display = ["label", "confidence", "user", "created_at"]
    list_filter = ["label", "created_at"]
    search_fields = ["user__username", "label"]
    readonly_fields = ["created_at", "image"]
