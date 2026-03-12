from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('health', views.health_check, name='health'),
    re_path(r'^customers/(?P<path>.*)$', views.proxy_customer_service, name='proxy-customer-service'),
    re_path(r'^service-b/(?P<path>.*)$', views.proxy_service_b, name='proxy-service-b'),
]
