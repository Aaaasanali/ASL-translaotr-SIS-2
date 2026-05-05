from django.db import models
from django.contrib.auth.models import User


class UploadImage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="uploaded_images", null=True, blank=True)
    image = models.ImageField(upload_to="uploads/")
    label = models.CharField(max_length=100, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.label or 'Unlabeled'} - {self.created_at}"
