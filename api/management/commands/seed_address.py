from django.core.management.base import BaseCommand
from api.Address.model import Address 
from api.Employee.model import Employee
from django.contrib.auth.models import User
from api.Company.model import Company
from faker import Faker
import random
import uuid

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Address model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Address entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        users = list(User.objects.all())
        companies = list(Company.objects.all())
        employees = list(Employee.objects.all())

        if not users:
            self.stdout.write(self.style.ERROR('No User instances available.'))
            return
        
        if not companies:
            self.stdout.write(self.style.ERROR('No companies instances available.'))
            return
        
        if not employees:
            self.stdout.write(self.style.ERROR('No employee instances available.'))
            return

        for _ in range(n):
            address = Address.objects.create(
                id=uuid.uuid4(),  # Ensure you generate a proper UUID
                address=fake.street_address(),
                city=fake.city(),
                state=fake.state(),
                pincode=fake.postcode(),
                company=random.choice(companies),
                employee=random.choice(employees),
                created_at=fake.date_time_this_decade(),
                updated_at=fake.date_time_this_decade(),
                created_by=random.choice(users),
                updated_by=random.choice(users),
                # timestamp=fake.date_time_this_decade()
            )
            self.stdout.write(self.style.SUCCESS(f'Successfully created Address: {address.id}'))
