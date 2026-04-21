from rest_framework import serializers

class WorkingTestSerializer(serializers.Serializer):
    mensaje_confirmacion = serializers.CharField(required=True, max_length=5000) 

