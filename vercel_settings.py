"""Read-only catalogue preview; no customer data or payment credentials."""
from Electronic.settings import *
import secrets

DEMO_MODE = True
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY') or secrets.token_urlsafe(48)
DEBUG = False
DATABASES['default']['NAME'] = BASE_DIR / 'demo.sqlite3'
MIDDLEWARE.insert(0, 'demo_middleware.CataloguePreviewMiddleware')
SESSION_ENGINE = 'django.contrib.sessions.backends.signed_cookies'
EMAIL_BACKEND = 'django.core.mail.backends.dummy.EmailBackend'
RAZOR_KEY_ID = ''
RAZOR_KEY_SECRET = ''


ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1,.vercel.app').split(',')
STATICFILES_DIRS = [BASE_DIR / 'staticfile']
STATIC_ROOT = BASE_DIR / 'static_collected'
ROOT_URLCONF = 'vercel_urls'
WSGI_APPLICATION = 'app.application'
EMAIL_HOST_USER = ''
EMAIL_HOST_PASSWORD = ''
