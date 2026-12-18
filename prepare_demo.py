"""Build a fresh catalogue database without historical users or orders."""
import os
import shutil
from pathlib import Path

# Keep catalogue images in the static source directory that Vercel discovers
# from the original Django settings as well as in collectstatic's output.
project_root = Path(__file__).resolve().parent
shutil.copytree(project_root / 'media', project_root / 'staticfile' / 'catalogue', dirs_exist_ok=True)

os.environ['DJANGO_SETTINGS_MODULE'] = 'vercel_settings'

import django
django.setup()

from django.core.management import call_command

call_command('migrate', interactive=False, verbosity=0)
call_command('loaddata', str(__import__('pathlib').Path(__file__).parent / 'demo_catalogue.json'), verbosity=0)
call_command('collectstatic', interactive=False, verbosity=0)
print('Catalogue demo database ready.')

