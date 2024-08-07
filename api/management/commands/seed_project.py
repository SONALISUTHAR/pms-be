from django.core.management.base import BaseCommand
from api.Company.model import Company
from api.Project.model import Project
from api.Status.model import Status  # Assuming you have a Status model defined
from faker import Faker
import random
from datetime import date, timedelta
from api.Employee.model import Employee
from django.contrib.auth.models import User

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the database with projects'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of projects to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        employees = list(Employee.objects.all())
        companies = list(Company.objects.all())
        statuses = list(Status.objects.all())
        users = list(User.objects.all())

        if not companies:
            self.stdout.write(self.style.ERROR('No companies found in the database.'))
            return
        
        if not statuses:
            self.stdout.write(self.style.ERROR('No statuses found in the database.'))
            return
        
        if not employees:
             self.stdout.write(self.style.ERROR('No Employee instances available.'))
             return
        
        if not users:
             self.stdout.write(self.style.ERROR('No User instances available.'))
             return

        for _ in range(n):
            company = random.choice(companies)
            status = random.choice(statuses)
            user = random.choice(users)

            project = Project.objects.create(
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                manager=random.choice(employees),
                status=status,
                company=company,
                start_date=date.today(),
                priority=fake.random_element(elements=['high', 'low', 'medium', 'highest']),
                due_Date=date.today() + timedelta(days=random.randint(15, 60)),
                created_by=user,
                updated_by=user,
            )
            self.stdout.write(self.style.SUCCESS(f'Project "{project.title}" created.'))
