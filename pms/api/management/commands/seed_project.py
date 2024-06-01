# your_app/management/commands/seed_project.py
import random
import string
from django.core.management.base import BaseCommand
from api.project.model import project
from api.company.model import company as co
from django.utils.crypto import get_random_string

class Command(BaseCommand):
    help = 'Seed the database with random projects'

    def add_arguments(self, parser):
        parser.add_argument('num_projects', type=int, help='Indicates the number of projects to be created')

    def handle(self, *args, **kwargs):
        num_projects = kwargs['num_projects']
        companies = co.objects.all()

        for _ in range(num_projects):
            company = random.choice(companies)

            project.objects.create(
                title=get_random_string(10),
                description=get_random_string(50),
                status=random.choice(['Pending', 'In Progress', 'Completed']),
                tags=random.choice(['Department head', 'Manager', 'Employee']),
                Owner_name=company,
            )

        self.stdout.write(self.style.SUCCESS(f'Successfully created {num_projects} projects.'))
