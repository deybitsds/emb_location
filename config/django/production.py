# Load the default config
from .base import *

# Set up .env
from config.env import env

# Set up to work only with .env data
DEBUG = False
# -> ALLOWED HOSTS
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS")
# -> CORS
#CORS_ALLOWED_ORIGINS = env.list("CORS_ALLOWED_ORIGINS")
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_HEADERS = list(default_headers) + [
    'x-ds-client-app', # Must be strictly lowercase here
]

# Production DB
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': env("DB_NAME"),
        'USER': env("DB_USER"),
        'PASSWORD': env("DB_PASSWORD"),
        'HOST': env("DB_HOST"),
        'PORT': env("DB_PORT"),
    }
}