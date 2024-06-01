# your_app/management/commands/seed_status.py
import random
import string
from django.core.management.base import BaseCommand
from api.status.model import status

class Command(BaseCommand):
    help = 'Seed the database with random status'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of status to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        for _ in range(n):
            status.objects.create(
                title=self._generate_random_string(100),
                description=self._generate_random_string(100),
                roles=self._generate_random_string(50)
            )
        self.stdout.write(self.style.SUCCESS(f'Successfully created {n} status.'))

    def _generate_random_string(self, length):
        letters = string.ascii_letters + string.digits
        return ''.join(random.choice(letters) for i in range(length))
