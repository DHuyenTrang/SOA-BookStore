import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings


@api_view(['GET'])
def health_check(request):
    """Health check endpoint"""
    return Response({
        'status': 'healthy',
        'service': 'api-gateway',
        'version': '1.0.0'
    })


@api_view(['GET'])
def index(request):
    """Index endpoint"""
    return Response({
        'message': 'Welcome to Book Store Microservices API Gateway',
        'services': {
            'customer-service': f"{settings.CUSTOMER_SERVICE_URL}/api/",
            'service-b': f"{settings.SERVICE_B_URL}/api/",
        },
        'endpoints': [
            '/api/health',
            '/api/',
            '/api/customers/',
            '/api/service-b/',
        ]
    })


@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE'])
def proxy_customer_service(request, path=''):
    """Proxy requests to Customer Service"""
    url = f"{settings.CUSTOMER_SERVICE_URL}/api/{path}"
    return proxy_request(request, url)


@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE'])
def proxy_service_b(request, path=''):
    """Proxy requests to Service B"""
    url = f"{settings.SERVICE_B_URL}/api/{path}"
    return proxy_request(request, url)


def proxy_request(request, url):
    """Forward request to backend service"""
    try:
        response = requests.request(
            method=request.method,
            url=url,
            headers={key: value for key, value in request.headers.items() 
                    if key.lower() not in ['host', 'connection']},
            params=request.GET,
            json=request.data if request.method != 'GET' else None,
            timeout=30
        )
        return Response(response.json(), status=response.status_code)
    except requests.RequestException as e:
        return Response(
            {'error': 'Service unavailable', 'detail': str(e)},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )
