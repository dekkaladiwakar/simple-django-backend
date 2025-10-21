# Simple Django Backend

A minimal Django REST API for learning ArgoCD deployment with Helm on Minikube.

## Features

- Django 4.2 + Django REST Framework
- Two API endpoints:
  - `GET /` - Home endpoint with version info
  - `GET /health` - Health check for Kubernetes probes
- Containerized with Docker
- Deployed via ArgoCD + Helm

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Run development server
python manage.py runserver

# Test endpoints
curl http://localhost:8000/
curl http://localhost:8000/health
```

## Docker Build

```bash
# Build image
docker build -t simple-django-backend:v1.0.0 .

# Run container
docker run -p 8000:8000 simple-django-backend:v1.0.0

# Test
curl http://localhost:8000/
```

## Environment Variables

- `APP_VERSION` - Application version (default: 1.0.0)
- `ENVIRONMENT` - Environment name (default: development)
- `DEBUG` - Django debug mode (default: True)
- `SECRET_KEY` - Django secret key
