from django.core.management.base import BaseCommand
from api.Company.model import Company  # Adjust the import to match the actual location of your model
from api.Address.model import Address
from faker import Faker
import random

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Company model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Company entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        # Ensure there are enough Address instances
        addresses = list(Address.objects.all())

        if not addresses:
            self.stdout.write(self.style.ERROR('No Address instances available.'))
            return

        company_types = ['IT', 'Non IT', 'OTHER']

        for _ in range(n):
            address = random.choice(addresses)
            
            company = Company.objects.create(
                name=fake.company(),
                address=address,
                description=fake.text(max_nb_chars=200),
                type=random.choice(company_types),
                active=random.choice([True, False]),
                owner_name=fake.name(),
                created_at=fake.date_time_this_year(),
                updated_at=fake.date_time_this_year()
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created Company: {company.name}'))

