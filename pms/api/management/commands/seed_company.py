# your_app/management/commands/seed_company.py
import random
import string
from django.core.management.base import BaseCommand
from api.company.model import company as co
from api.address.model import address

class Command(BaseCommand):
    help = 'Seed the database with random company'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of companies to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        addresses = address.objects.all()
        for _ in range(n):
            company = co.objects.create(
                name=self._generate_random_string(20),
                address_id=random.choice(addresses),
                description=self._generate_random_string(200),
                type=random.choice(['IT', 'Non IT', 'OTHER']),
                owner_name=self._generate_random_string(10)
            )
        self.stdout.write(self.style.SUCCESS(f'Successfully created {n} companies.'))

    def _generate_random_string(self, length):
        letters = string.ascii_letters
        return ''.join(random.choice(letters) for _ in range(length))
