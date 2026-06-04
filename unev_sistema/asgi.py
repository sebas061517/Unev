"""
ASGI config for unev_sistema project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'unev_sistema.settings')

application = get_asgi_application()

