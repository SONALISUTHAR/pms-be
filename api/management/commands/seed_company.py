from django.core.management.base import BaseCommand
from api.Company.model import Company  # Adjust the import to match the actual location of your model
from api.Address.model import Address  # Adjust the import to match the actual location of your model
#from api.Employee.model import Employee  # Adjust the import to match the actual location of your model
from faker import Faker
import random
import uuid

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Company model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Company entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        # addresses = list(Address.objects.all())
        #employees = list(Employee.objects.all())

        # if not addresses:
        #     self.stdout.write(self.style.ERROR('No Address instances available.'))
        #     return

        # if not employees:
        #     self.stdout.write(self.style.ERROR('No Employee instances available.'))
        #     return

        company_types = ['IT', 'Non IT', 'OTHER']

        for _ in range(n):
            # address = random.choice(addresses)
            # created_by = random.choice(employees)
            # updated_by = random.choice(employees)
            company_id = uuid.uuid4()
            contact_phone = fake.phone_number()
            company = Company.objects.create(
                id=company_id,
                name=fake.company(),
                # address=address,
                description=fake.text(max_nb_chars=200),
                type=random.choice(company_types),
                active=random.choice([True, False]),
                contact_person=fake.name(), 
                contact_phone = contact_phone[:10],
                contact_email=fake.email(), 
                created_at=fake.date_time_this_year(),
                updated_at=fake.date_time_this_year(),
                # created_by=created_by,
                # updated_by=updated_by,
                timestamp=fake.date_time_this_year()
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created Company with id {company_id}: {company.name}'))
