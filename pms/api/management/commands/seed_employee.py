from django.core.management.base import BaseCommand
from api.company.model import company
from api.address.model import address
from api.Employee.model import Employee
import uuid
import random
import faker

fake = faker.Faker()

class Command(BaseCommand):
    help = 'Seed the database with initial data for Employee model'

    def add_arguments(self, parser):
        parser.add_argument('num_records', type=int, help='The number of employee records to create')

    def handle(self, *args, **kwargs):
        num_records = kwargs['num_records']
        
        # Ensure there are companies and addresses to reference
        addresses = [
            address.objects.create(
                id=uuid.uuid4(),
                address=fake.street_address(),
                city=fake.city(),
                state=fake.state(),
                pincode=fake.postcode()
            )
            for _ in range(5)
        ]

        companies = [
            company.objects.create(
                name=fake.company(),
                address_id=random.choice(addresses),
                description=fake.catch_phrase(),
                type=random.choice(['IT', 'Non IT', 'OTHER']),
                owner_name=fake.name()
            )
            for _ in range(3)
        ]

        positions = ['Manager', 'Software Engineer', 'Project Leader']

        for _ in range(num_records):
            Employee.objects.create(
                id=uuid.uuid4(),
                name=fake.name(),
                email=fake.email(),
                address_id=random.choice(addresses),
                phone=fake.phone_number()[:10],
                about=fake.text(),
                position=random.choice(positions),
                company_name=random.choice(companies)
            )

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded the database with {num_records} employee records'))
