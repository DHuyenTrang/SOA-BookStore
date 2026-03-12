"""
URL Configuration for Service B
"""
from django.urls import path, include

urlpatterns = [
    path('api/', include('api.urls')),
]
