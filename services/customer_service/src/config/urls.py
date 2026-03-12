"""
URL Configuration for Service A
"""
from django.urls import path, include

urlpatterns = [
    path('api/', include('api.urls')),
]
