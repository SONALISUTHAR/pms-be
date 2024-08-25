"""
ASGI config for pms project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.0/howto/deployment/asgi/
"""

import os
from dotenv import load_dotenv
load_dotenv(override=True)
from django.core.asgi import get_asgi_application

ENV = os.getenv("ENV")

if ENV == "local":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.local')
elif ENV == "development":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.development')
elif ENV == "stage":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.stage')
elif ENV == "production":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.production')

application = get_asgi_application()
