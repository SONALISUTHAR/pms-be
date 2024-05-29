# your_app/management/commands/seed_company.py

import random
from django.core.management.base import BaseCommand
from faker import Faker
from api.company.model import company

class Command(BaseCommand):
    help = 'Seed the database with company data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='The number of companies to create')

    def handle(self, *args, **kwargs):
        fake = Faker()
        n = kwargs['n']

        for _ in range(n):
            company_data = {
                'name': fake.company(),
                'location': fake.city(),
                'about': fake.text(max_nb_chars=200),
                'type': random.choice(['IT', 'Non IT', 'OTHER']),
                'added_date': fake.date_time_this_month(),
                'active': fake.boolean()
            }

            company_obj, created = company.objects.get_or_create(
                name=company_data['name'],
                defaults=company_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created company: {company_obj.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Company already exists: {company_obj.name}'))
