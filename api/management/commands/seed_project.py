# api/management/commands/seed_projects.py

import uuid
from django.core.management.base import BaseCommand
from api.Company.model import Company as co 
from api.Project.model import Project as pd  
from faker import Faker
import random
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Seed the database with projects'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of projects to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        fake = Faker()

        companies = co.objects.all()

        if not companies.exists():
            self.stdout.write(self.style.ERROR('No companies found in the database.'))
            return

        for _ in range(n):
            company = fake.random_element(elements=companies)
            project = pd.objects.create(
                id=uuid.uuid4(),
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                status=fake.random_element(elements=['Pending', 'Ongoing', 'Completed']),
                #tags=fake.random_element(elements=[('Departement head', 'dh'), ('manager', 'manager'), ('employee', 'employee')]),
                owner_name=company,
                priority = fake.random_element(elements=['high', 'low', 'medium']),
                due_Date = date.today() + timedelta(days=random.randint(15, 60)),
            )
            self.stdout.write(self.style.SUCCESS(f'Project "{project.title}" created.'))



    