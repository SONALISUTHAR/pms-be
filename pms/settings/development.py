from .base import *
import os
from dotenv import load_dotenv
load_dotenv(override=True)

USER = os.getenv("D_USER")
HOST = os.getenv("D_HOST")
PORT = os.getenv("D_PORT")
DB = os.getenv("D_DB")
PASS = os.getenv("D_PASS")
BASE_URL = os.getenv("BASE_URL")

DEBUG = True
ALLOWED_HOSTS = ["https://pms-dev.humbingo.in"]


CORS_ALLOWED_ORIGINS = [ 
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "https://pms-dev.humbingo.in",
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