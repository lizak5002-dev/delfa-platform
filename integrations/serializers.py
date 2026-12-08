from rest_framework import serializers


class SyncPayloadSerializer(serializers.Serializer):
    """Простой сериализатор для приёма любого JSON от 1С."""
    entity_type = serializers.CharField(max_length=50)
    data = serializers.JSONField()

    def validate_entity_type(self, value):
        allowed = ["student", "grade", "attendance", "contract"]
        if value not in allowed:
            raise serializers.ValidationError(f"Тип сущности должен быть одним из: {allowed}")
        return value