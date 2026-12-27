"""Support for the public demo (DEMO_MODE=True): fake clients that reset every 30 minutes."""
import time
from threading import Lock

from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.core.management import call_command
from django.db import transaction

from .models import Categories, Info

# Public on purpose: the login page shows them.
DEMO_USERNAME = 'demo'
DEMO_PASSWORD = 'demo-crm-2026'

RESET_SECONDS = 30 * 60
CLIENTS = [
    ('Omar', 'Nabil', 178, 82, '450.00', 'Nasr City, Cairo', 'VIP'),
    ('Salma', 'Adel', 165, 58, '300.00', 'Dokki, Giza', 'Regular'),
    ('Karim', 'Fouad', 181, 90, '520.00', 'Smouha, Alexandria', 'VIP'),
    ('Nour', 'Hany', 170, 64, '150.00', 'Maadi, Cairo', 'New'),
    ('Laila', 'Samir', 162, 55, '275.00', 'Tanta', 'Regular'),
    ('Tarek', 'Zaki', 175, 77, '390.00', 'Heliopolis, Cairo', 'Regular'),
]


@transaction.atomic
def reset_demo_data():
    # Fixed ID and salt, so a session stays valid on every server instance.
    User.objects.update_or_create(id=1, defaults={
        'username': DEMO_USERNAME,
        'password': make_password(DEMO_PASSWORD, salt='crm-public-demo'),
    })
    Info.objects.all().delete()
    Categories.objects.all().delete()
    categories = {
        name: Categories.objects.create(id=number, name=name)
        for number, name in enumerate(('VIP', 'Regular', 'New'), start=1)
    }
    for number, (first, last, tall, weight, price, address, category) in enumerate(CLIENTS, start=1):
        client = Info.objects.create(
            id=number, fName=first, lName=last, tall=tall, weight=weight, price=price, addres=address
        )
        client.categories.add(categories[category])


class DemoResetMiddleware:
    """Creates the demo database on the first request and resets it from time to time."""

    def __init__(self, get_response):
        self.get_response = get_response
        self.last_reset = None
        self.lock = Lock()

    def __call__(self, request):
        with self.lock:
            now = time.monotonic()
            if self.last_reset is None:
                call_command('migrate', verbosity=0, interactive=False)
            if self.last_reset is None or now - self.last_reset > RESET_SECONDS:
                reset_demo_data()
                self.last_reset = now
        return self.get_response(request)


def demo_context(request):
    if not settings.DEMO_MODE:
        return {}
    return {'demo_username': DEMO_USERNAME, 'demo_password': DEMO_PASSWORD}
