# your_app/management/commands/seed_project.py

import random
from django.core.management.base import BaseCommand
from faker import Faker
from api.Employee.model import Employee
from api.project.model import project


class Command(BaseCommand):
    help = 'Seed the database with project data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='The number of projects to create')

    def handle(self, *args, **kwargs):
        fake = Faker()
        n = kwargs['n']

        employees = Employee.objects.all()

        if not employees.exists():
            self.stdout.write(self.style.WARNING('No employees found. Please seed employees first.'))
            return

        for _ in range(n):
            employee = random.choice(employees)

            project_data = {
                'title': fake.sentence(nb_words=4),
                'description': fake.text(max_nb_chars=100),
                'owner': fake.name(),
                'status': random.choice(['In Progress', 'Completed', 'On Hold']),
                'tags': random.choice(['Departement head', 'manger', 'employee']),
                'employee': employee
            }

            project_obj, created = project.objects.get_or_create(
                title=project_data['title'],
                defaults=project_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created project: {project_obj.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Project already exists: {project_obj.title}'))
