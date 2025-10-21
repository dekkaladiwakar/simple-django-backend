from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime
import os


@api_view(['GET'])
def home(request):
    """Main endpoint with app info"""
    return Response({
        'message': 'Hello from Django Backend - GitOps Demo!',
        'version': os.environ.get('APP_VERSION', '1.0.1'),
        'environment': os.environ.get('ENVIRONMENT', 'development'),
        'timestamp': datetime.now().isoformat(),
        'gitops_status': 'Updated via GitOps workflow!',
    })


@api_view(['GET'])
def health(request):
    """Health check endpoint for Kubernetes probes"""
    return Response({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
    })
