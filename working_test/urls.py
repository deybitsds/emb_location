from django.urls import path
from .views import WorkingTestViewSet

urlpatterns = [
    path('api/working_test/', WorkingTestViewSet.as_view({'post': 'working_test'}), name='working_test')
]

