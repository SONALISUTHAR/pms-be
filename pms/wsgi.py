"""
WSGI config for pms project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.0/howto/deployment/wsgi/
"""

import os
from dotenv import load_dotenv
load_dotenv(override=True)
from django.core.wsgi import get_wsgi_application

ENV = os.getenv("ENV")

if ENV == "local":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.local')
elif ENV == "development":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.development')
elif ENV == "stage":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.stage')
elif ENV == "production":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.production')

application = get_wsgi_application()
