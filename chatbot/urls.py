from django.urls import path
from .views import ChatbotViewSet
from .views import store_location, show_locations

urlpatterns = [
    path('api/conversation/', ChatbotViewSet.as_view({'post': 'conversation'}), name='chatbot_conversation'),
    path('store/', store_location, name='store_location'),
    path('show/',  show_locations,  name='show_locations'),
]
