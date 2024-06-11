
from django.core.management.base import BaseCommand
from api.Address.model import Address  # Adjust the import to match the actual location of your model
import uuid
from faker import Faker

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Address model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Address entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        for _ in range(n):
            address = Address.objects.create(
                id=uuid.uuid4(),  # Ensure you generate a proper UUID
                address=fake.street_address(),
                city=fake.city(),
                state=fake.state(),
                pincode=fake.postcode()
            )
            self.stdout.write(self.style.SUCCESS(f'Successfully created Address: {address.id}'))
