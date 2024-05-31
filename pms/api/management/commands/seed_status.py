# your_app/management/commands/seed_status.py
from django.core.management.base import BaseCommand
from faker import Faker
from api.status.model import status

class Command(BaseCommand):
    help = 'Seed the database with status data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='The number of statuses to create')

    def handle(self, *args, **kwargs):
        fake = Faker()
        n = kwargs['n']

        for _ in range(n):
            status_data = {
                'title': fake.word(),
                'description': fake.sentence(),
                'roles': fake.word()
            }

            status_obj, created = status.objects.get_or_create(
                title=status_data['title'],
                defaults=status_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created status: {status_obj.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Status already exists: {status_obj.title}'))
