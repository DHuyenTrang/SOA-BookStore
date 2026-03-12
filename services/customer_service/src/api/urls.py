from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('health', views.health_check, name='health'),
    path('customers/', views.CustomerListView.as_view(), name='customer-list'),
    path('customers/<int:pk>/', views.CustomerDetailView.as_view(), name='customer-detail'),
]
