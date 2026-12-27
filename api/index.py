"""Entry point for the public demo on Vercel."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'crm'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crm.settings')

from django.core.wsgi import get_wsgi_application  # noqa: E402

app = get_wsgi_application()
