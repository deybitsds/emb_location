from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/',        admin.site.urls),
    path('chatbot/',      include('chatbot.urls')),
    path('working_test/', include('working_test.urls')),
    path('ubi/',          include('chatbot.urls')),   # <-- add this
]
