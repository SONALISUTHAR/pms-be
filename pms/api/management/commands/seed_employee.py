# your_app/management/commands/seed_employee.py
import random
import string
from django.core.management.base import BaseCommand
from api.Employee.model import Employee
from api.address.model import address as ad
from api.company.model import company as co
from django.utils.crypto import get_random_string

class Command(BaseCommand):
    help = 'Seed the database with random employees'

    def add_arguments(self, parser):
        parser.add_argument('num_employees', type=int, help='Indicates the number of employees to be created')

    def handle(self, *args, **kwargs):
        num_employees = kwargs['num_employees']
        addresses = ad.objects.all()
        companies = co.objects.all()
        positions = ['Manager', 'Software Engineer', 'Project Leader']

        for _ in range(num_employees):
            address = random.choice(addresses)
            company = random.choice(companies)
            position = random.choice(positions)

            Employee.objects.create(
                name=get_random_string(10),
                email=f"{get_random_string(5)}@example.com",
                address_id=address,
                phone=''.join(random.choices(string.digits, k=10)),
                about=get_random_string(50),
                position=position,
                company_name=company,
            )

        self.stdout.write(self.style.SUCCESS(f'Successfully created {num_employees} employees.'))
