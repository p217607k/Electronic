import os
os.environ['DJANGO_SETTINGS_MODULE'] = 'vercel_settings'
from django.core.wsgi import get_wsgi_application
from django.conf import settings
from whitenoise import WhiteNoise
application = WhiteNoise(get_wsgi_application())
application.add_files(settings.MEDIA_ROOT, prefix=settings.MEDIA_URL)
