from django.core.management.base import BaseCommand
from api.Status.model import Status
from faker import Faker
from api.Employee.model import Employee
from django.contrib.auth.models import User
import random

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Status model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Status entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        employees = list(Employee.objects.all())
        users = list(User.objects.all())

        if not employees:
             self.stdout.write(self.style.ERROR('No Employee instances available.'))
             return
        
        if not users:
             self.stdout.write(self.style.ERROR('No user instances available.'))
             return

        #roles_list = ['Admin', 'User', 'Manager', 'Guest', 'Employee']
        # Define the list of titles
        titles = ["TODO", "InProgress", "Block", "Done", "Complete"]
        for _ in range(n):
            status = Status.objects.create(
                title=random.choice(titles),
                description=fake.sentence(),
                # roles=fake.random.choice(roles_list),
                created_by=random.choice(users),
                updated_by=random.choice(users),
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created Status: {status.title}'))
