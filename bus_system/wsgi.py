import os
import sys

path = '/home/yourusername/bussystem'   # Path to your project folder
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'bus_system.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
