from django.core.management.base import BaseCommand
from api.Employee.model import Employee 
from api.Address.model import Address
from api.Company.model import Company
# from api.Position.model import Position
from django.contrib.auth.models import User
from faker import Faker
import random
import uuid

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Employee model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Employee entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        # addresses = list(Address.objects.all())
        companies = list(Company.objects.all())
        # positions = list(Position.objects.all())
        users = list(User.objects.all())

        # if not addresses:
        #     self.stdout.write(self.style.ERROR('No Address instances available.'))
        #     return
        
        if not companies:
            self.stdout.write(self.style.ERROR('No Company instances available.'))
            return
        
        # if not positions:
        #     self.stdout.write(self.style.ERROR('No Position instances available.'))
        #     return
        
        if not users:
            self.stdout.write(self.style.ERROR('No user instances available.'))
            return

        for _ in range(n):
            # address = random.choice(addresses)
            company = random.choice(companies)
            # position = random.choice(positions)
            user = random.choice(users)

            employee = Employee.objects.create(
                id=uuid.uuid4(),
                name=fake.name(),
                email=fake.email(),
                # address=address,
                phone=fake.phone_number()[:10],
                about=fake.text(),
                # position=position,
                company=company,
                user=user,
            )
            self.stdout.write(self.style.SUCCESS(f'Successfully created Employee: {employee.id}'))
