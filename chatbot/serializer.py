from rest_framework import serializers
from django.conf import settings
import jwt
import base64
import binascii
import io
from PIL import Image, UnidentifiedImageError

class ChatbotMessageSerializer(serializers.Serializer):
    pregunta_usuario = serializers.CharField(required=False, max_length=5000) 
    image_uri = serializers.CharField(required=False, allow_null=True)
    idConversacion = serializers.CharField(required=True, allow_null=False)
    idContabilidad = serializers.CharField(required=True, allow_null=False)

    def validate(self, attrs):

        pregunta_usuario = attrs.get('pregunta_usuario')
        image_uri = attrs.get('image_uri')

        if not pregunta_usuario and not image_uri:
            raise serializers.ValidationError("Error, debe haber un mensaje o una imagen.")
        return attrs

    def validate_image_uri(self, value):

        if not value:
            return None

        if not isinstance(value, str):
            raise serializers.ValidationError("image_uri debe ser un string")

        if ";base64," in value:
            header, imgstr = value.split(';base64,')
        else:
            imgstr = value

        try:
            decoded_file = base64.b64decode(imgstr)
        except (TypeError, binascii.Error):
            raise serializers.ValidationError("Base64 string invalido")

        try:
            image_data = io.BytesIO(decoded_file)
            image = Image.open(image_data)
            image.verify() 
        except (UnidentifiedImageError, OSError):
            raise serializers.ValidationError("El string no es un archivo valido de imagen")

        return value