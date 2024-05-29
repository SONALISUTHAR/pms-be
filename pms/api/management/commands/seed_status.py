# your_app/management/commands/seed_status.py

import random
from django.core.management.base import BaseCommand
from faker import Faker
from api.status.model import status

class Command(BaseCommand):
    help = 'Seed the database with status data'

    def handle(self, *args, **kwargs):
        fake = Faker()

        # Number of status entries to create
        num_status = 10  # You can adjust this as needed

        for _ in range(num_status):
            status_data = {
                'title': fake.word(),
                'description': fake.sentence(),
                'tags': fake.word()
            }

            status_obj, created = Status.objects.get_or_create(
                title=status_data['title'],
                defaults=status_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created status: {status_obj.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Status already exists: {status_obj.title}'))
