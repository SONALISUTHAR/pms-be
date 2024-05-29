# your_app/management/commands/seed_employee.py

import random
from django.core.management.base import BaseCommand
from faker import Faker
from api.company.model import company as companyModel
from api.Employee.model import Employee

class Command(BaseCommand):
    help = 'Seed the database with employee data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='The number of employees to create')

    def handle(self, *args, **kwargs):
        fake = Faker()
        n = kwargs['n']

        companies = companyModel.objects.all()

        if not companies.exists():
            self.stdout.write(self.style.WARNING('No companies found. Please seed companies first.'))
            return

        for _ in range(n):
            company = random.choice(companies)

            employee_data = {
                'name': fake.unique.name(),
                'email': fake.unique.email(),
                'address': fake.address(),
                'phone': fake.msisdn()[:10],  # Ensure the phone number has at most 10 characters
                'about': fake.text(max_nb_chars=200),
                'position': random.choice(['MANNGER', 'Software Engineer', 'ProjectLeader']),
                'company': company
            }

            employee_obj, created = Employee.objects.get_or_create(
                name=employee_data['name'],
                defaults=employee_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created employee: {employee_obj.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Employee already exists: {employee_obj.name}'))
