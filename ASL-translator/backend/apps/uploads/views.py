import base64
import io
from django.core.files.base import ContentFile
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from PIL import Image

from .models import UploadImage
from .serializers import UploadImageSerializer

# Import the ML model
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from model import ASLClassifier

classifier = ASLClassifier()


class UploadImageViewSet(viewsets.ModelViewSet):
    serializer_class = UploadImageSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            return UploadImage.objects.filter(user=user)
        return UploadImage.objects.none()

    @action(detail=False, methods=["post"], permission_classes=[AllowAny])
    def predict(self, request):
        """Predict and save uploaded image"""
        image_data = request.data.get("image")
        if not image_data:
            return Response({"detail": "No image provided"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # Decode base64 image
            if "," in image_data:
                image_data = image_data.split(",", 1)[1]
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes))
        except Exception:
            return Response({"detail": "Invalid image format"}, status=status.HTTP_400_BAD_REQUEST)

        # Get prediction from ML model
        result = classifier.predict(image)

        # Save to database if user is authenticated
        if request.user.is_authenticated:
            upload = UploadImage.objects.create(
                user=request.user,
                image=ContentFile(image_bytes, name=f"upload_{request.user.id}_{id(image)}.jpg"),
                label=result.get("label"),
                confidence=result.get("confidence"),
            )
            return Response(
                {
                    **result,
                    "upload_id": upload.id,
                    "saved": True,
                },
                status=status.HTTP_200_OK,
            )

        return Response(result, status=status.HTTP_200_OK)
