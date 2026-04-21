# Load the default config
from .base import *

# Set up .env
from config.env import env

# Set up to work with everything
ALLOWED_HOSTS = ["*"]

# CORS_ALLOWED_ORIGINS = [*]
CORS_ALLOW_ALL_ORIGINS = True

# Local DB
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
