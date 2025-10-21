from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime
import os


@api_view(['GET'])
def home(request):
    """Main endpoint with app info"""
    return Response({
        'message': 'Hello from Django Backend!',
        'version': os.environ.get('APP_VERSION', '1.0.0'),
        'environment': os.environ.get('ENVIRONMENT', 'development'),
        'timestamp': datetime.now().isoformat(),
    })


@api_view(['GET'])
def health(request):
    """Health check endpoint for Kubernetes probes"""
    return Response({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
    })
