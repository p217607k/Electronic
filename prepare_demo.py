"""Build a fresh catalogue database without historical users or orders."""
import os

os.environ['DJANGO_SETTINGS_MODULE'] = 'vercel_settings'

import django
django.setup()

from django.core.management import call_command

call_command('migrate', interactive=False, verbosity=0)
call_command('loaddata', str(__import__('pathlib').Path(__file__).parent / 'demo_catalogue.json'), verbosity=0)
print('Catalogue demo database ready.')

