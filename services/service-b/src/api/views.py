from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def health_check(request):
    """Health check endpoint"""
    return Response({
        'status': 'healthy',
        'service': 'service-b',
        'version': '1.0.0'
    })


@api_view(['GET'])
def index(request):
    """Index endpoint"""
    return Response({
        'message': 'Welcome to Service B API',
        'endpoints': [
            '/api/health',
            '/api/',
        ]
    })
