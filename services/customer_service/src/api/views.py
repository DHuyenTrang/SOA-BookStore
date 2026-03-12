from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Customer
from .serializers import CustomerSerializer, CustomerCreateSerializer, CustomerUpdateSerializer


@api_view(['GET'])
def health_check(request):
    """Health check endpoint"""
    return Response({
        'status': 'healthy',
        'service': 'customer-service',
        'version': '1.0.0'
    })


@api_view(['GET'])
def index(request):
    """Index endpoint"""
    return Response({
        'message': 'Welcome to Customer Service API',
        'endpoints': [
            'GET    /api/health',
            'GET    /api/',
            'GET    /api/customers/',
            'POST   /api/customers/',
            'GET    /api/customers/<id>/',
            'PUT    /api/customers/<id>/',
            'PATCH  /api/customers/<id>/',
            'DELETE /api/customers/<id>/',
        ]
    })


class CustomerListView(APIView):
    def get(self, request):
        """List all customers."""
        customers = Customer.objects.all().order_by('-created_at')
        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data)

    def post(self, request):
        """Register a new customer."""
        serializer = CustomerCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                CustomerSerializer(serializer.instance).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CustomerDetailView(APIView):
    def _get_customer(self, pk):
        return get_object_or_404(Customer, pk=pk)

    def get(self, request, pk):
        """Retrieve a customer by ID."""
        customer = self._get_customer(pk)
        return Response(CustomerSerializer(customer).data)

    def put(self, request, pk):
        """Full update of a customer."""
        customer = self._get_customer(pk)
        serializer = CustomerUpdateSerializer(customer, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(CustomerSerializer(serializer.instance).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        """Partial update of a customer."""
        customer = self._get_customer(pk)
        serializer = CustomerUpdateSerializer(customer, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(CustomerSerializer(serializer.instance).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """Delete a customer."""
        customer = self._get_customer(pk)
        customer.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

