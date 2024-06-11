from django.core.management.base import BaseCommand
from api.Address.model import Address  # Adjust the import to match the actual location of your model
#from api.Employee.model import Employee  # Adjust the import to match the actual location of your model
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

        # employees = list(Employee.objects.all())

        # if not employees:
        #     self.stdout.write(self.style.ERROR('No Employee instances available.'))
        #     return

        for _ in range(n):
            address = Address.objects.create(
                id=uuid.uuid4(),  # Ensure you generate a proper UUID
                address=fake.street_address(),
                city=fake.city(),
                state=fake.state(),
                pincode=fake.postcode(),
                created_at=fake.date_time_this_decade(),
                updated_at=fake.date_time_this_decade(),
                # created_by=random.choice(employees),
                # updated_by=random.choice(employees),
                timestamp=fake.date_time_this_decade()
            )
            self.stdout.write(self.style.SUCCESS(f'Successfully created Address: {address.id}'))
