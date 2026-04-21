import traceback
from .serializer import WorkingTestSerializer
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from rest_framework.permissions import AllowAny

class WorkingTestViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    serializer_class = WorkingTestSerializer

    def working_test(self, request):
        serializer = WorkingTestSerializer(data=request.data)
        serializer.is_valid()

        mensaje_confirmacion = serializer.validated_data['mensaje_confirmacion']
        return Response({"response": f"Hola, la aplicación esta funcionando correctamente, tu mensaje fue: <<{mensaje_confirmacion}>>"})