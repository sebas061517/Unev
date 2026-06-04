"""
WSGI config for unev_sistema project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'unev_sistema.settings')

application = get_wsgi_application()

