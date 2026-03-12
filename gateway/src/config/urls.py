"""
URL Configuration for API Gateway
"""
from django.urls import path, include

urlpatterns = [
    path('api/', include('api.urls')),
]
