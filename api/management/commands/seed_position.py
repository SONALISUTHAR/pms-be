import random
import uuid
from django.core.management.base import BaseCommand
from api.Employee.model import Employee  # Adjust the import based on the actual location of the Employee model
from api.Position.model import Position  # Adjust the import based on the actual location of the Position model
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seed database with n Position records'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='nber of Position records to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        # employees = Employee.objects.all()
        # if not employees.exists():
        #     self.stdout.write(self.style.ERROR('No Employee records found. Create Employee records first.'))
        #     return

        titles_and_descriptions = [
            ('Software Developer', 'Responsible for developing and maintaining software applications.'),
            ('Project Manager', 'Oversees projects to ensure they are completed on time and within budget.'),
            ('Data Analyst', 'Analyzes data to help businesses make informed decisions.'),
            ('System Administrator', 'Maintains and supports IT infrastructure and systems.'),
            ('Quality Assurance Engineer', 'Ensures that software products meet quality standards.'),
            ('DevOps Engineer', 'Integrates and automates IT processes between software development and operations.'),
            ('Product Manager', 'Guides the development of products from conception to launch.'),
            ('UI/UX Designer', 'Designs user interfaces and experiences for software applications.'),
            ('Technical Support Specialist', 'Provides technical assistance to users.'),
            ('Network Engineer', 'Designs, implements, and maintains computer networks.'),
        ]

        positions = []
        for _ in range(n):
            # employee = random.choice(employees)
            title, description = random.choice(titles_and_descriptions)
            position = Position(
                title=title,
                description=description,
                tag=f'Tag {_}',
                # created_by=employee,
                # updated_by=employee,
                created_at=timezone.now(),
                updated_at=timezone.now(),
                timestamp=timezone.now()
            )
            positions.append(position)

        Position.objects.bulk_create(positions)
        self.stdout.write(self.style.SUCCESS(f'Successfully created {n} Position records'))
