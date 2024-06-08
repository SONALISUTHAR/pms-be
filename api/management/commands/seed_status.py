from django.core.management.base import BaseCommand
from api.Status.model import Status  # Adjust the import to match the actual location of your model
from faker import Faker

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Status model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Status entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        roles_list = ['Admin', 'User', 'Manager', 'Guest', 'Employee']  # Example roles, adjust as needed

        for _ in range(n):
            status = Status.objects.create(
                title=fake.word(),
                description=fake.sentence(),
                roles=fake.random.choice(roles_list)
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created Status: {status.title}'))
