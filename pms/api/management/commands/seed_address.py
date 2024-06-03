# your_app/management/commands/seed_address.py
import random
import string
from django.core.management.base import BaseCommand
from api.address.model import address

class Command(BaseCommand):
    help = 'Seed the database with random address'

    def add_arguments(self, parser):
        parser.add_argument('num_addresses', type=int, help='Indicates the number of addresses to be created')

    def handle(self, *args, **kwargs):
        num_addresses = kwargs['num_addresses']
        for _ in range(num_addresses):
            address.objects.create(
                address=self._generate_random_string(50),
                city=self._generate_random_string(20),
                state=self._generate_random_string(20),
                pincode=random.randint(10000, 99999)
            )
        self.stdout.write(self.style.SUCCESS(f'Successfully created {num_addresses} addresses.'))

    def _generate_random_string(self, length):
        letters = string.ascii_letters + string.digits
        return ''.join(random.choice(letters) for i in range(length))
