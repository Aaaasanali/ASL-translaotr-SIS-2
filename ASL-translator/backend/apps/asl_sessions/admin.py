from django.contrib import admin
from .models import Session


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ["user", "started_at", "ended_at", "status"]
    list_filter = ["status", "started_at"]
    search_fields = ["user__username"]
