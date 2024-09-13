from .base import *
import os
from dotenv import load_dotenv
load_dotenv(override=True)

USER = os.getenv("USER")
HOST = os.getenv("HOST")
PORT = os.getenv("PORT")
DB = os.getenv("DB")
PASS = os.getenv("PASS")
BASE_URL = os.getenv("BASE_URL")

DEBUG = False
ALLOWED_HOSTS = [ "https://pms-stage.humbingo.in"]

CORS_ALLOWED_ORIGINS = [ 
    "https://pms-stage.humbingo.in",
]

DATABASES = {
     'default': {
         'ENGINE': 'django.db.backends.postgresql',
         'NAME': DB,
         'HOST': HOST,
         'PORT': PORT,
         'USER':USER,
         'PASSWORD': PASS
     }
}