# api/management/commands/seed_projects.py

import uuid
from django.core.management.base import BaseCommand
from api.company.model import company as co # Adjust the import as per your actual company model location
from api.project.model import project as pd  # Adjust the import as per your actual project model location
from faker import Faker

class Command(BaseCommand):
    help = 'Seed the database with projects'

    def add_arguments(self, parser):
        parser.add_argument('num', type=int, help='Indicates the number of projects to be created')

    def handle(self, *args, **kwargs):
        num = kwargs['num']
        fake = Faker()

        companies = co.objects.all()

        if not companies.exists():
            self.stdout.write(self.style.ERROR('No companies found in the database.'))
            return

        for _ in range(num):
            company = fake.random_element(elements=companies)
            project = pd.objects.create(
                id=uuid.uuid4(),
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                status=fake.random_element(elements=['Pending', 'Ongoing', 'Completed']),
                tags=fake.random_element(elements=[('Departement head', 'dh'), ('manager', 'manager'), ('employee', 'employee')]),
                Owner_name=company
            )
            self.stdout.write(self.style.SUCCESS(f'Project "{project.title}" created.'))
