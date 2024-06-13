from django.core.management.base import BaseCommand
from api.Company.model import Company
from api.Project.model import Project
from api.Status.model import Status  # Assuming you have a Status model defined
from faker import Faker
import random
from datetime import date, timedelta
from api.Employee.model import Employee

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the database with projects'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of projects to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        employees = list(Employee.objects.all())
        companies = list(Company.objects.all())
        statuses = list(Status.objects.all())  # Assuming Status model is properly defined

        if not companies:
            self.stdout.write(self.style.ERROR('No companies found in the database.'))
            return
        
        if not statuses:
            self.stdout.write(self.style.ERROR('No statuses found in the database.'))
            return
        
        if not employees:
             self.stdout.write(self.style.ERROR('No Employee instances available.'))
             return

        for _ in range(n):
            company = random.choice(companies)
            status = random.choice(statuses)

            project = Project.objects.create(
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                status=status,
                company_name=company,  # Corrected field name to match the Project model
                priority=fake.random_element(elements=['high', 'low', 'medium', 'highest']),
                due_Date=date.today() + timedelta(days=random.randint(15, 60)),  # Corrected field name to match the Project model
                created_by=random.choice(employees),
                updated_by=random.choice(employees),
            )
            self.stdout.write(self.style.SUCCESS(f'Project "{project.title}" created.'))
