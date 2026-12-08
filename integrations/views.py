from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import SyncPayloadSerializer
from .models import SyncLog


class SyncFrom1CView(APIView):
    """
    Endpoint для приёма данных из 1С.
    Ожидает POST с JSON: {"entity_type": "student", "data": {...}}
    """

    def post(self, request):
        serializer = SyncPayloadSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        entity_type = serializer.validated_data["entity_type"]
        payload = serializer.validated_data["data"]

        # Сохраняем лог для проверки
        SyncLog.objects.create(
            entity_type=entity_type,
            payload=payload,
        )

        return Response(
            {"status": "ok", "message": f"Данные типа '{entity_type}' приняты"},
            status=status.HTTP_201_CREATED,
        )