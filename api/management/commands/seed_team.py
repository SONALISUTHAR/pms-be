# api/management/commands/create_team_records.py

from django.core.management.base import BaseCommand
from django.utils import timezone
from api.Employee.model import Employee
from api.Project.model import Project
from api.Team.model import Team
from django.contrib.auth.models import User
from faker import Faker
import random

class Command(BaseCommand):
    help = 'Create n number of Team records'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of teams to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        faker = Faker()

        employees = Employee.objects.all()
        projects = Project.objects.all()
        users = User.objects.all()

        for _ in range(n):
            title = faker.job()
            description = faker.text()
            project = random.choice(projects)
            leader = random.choice(employees)
            created_by = random.choice(users)
            updated_by = random.choice(users)


            team = Team.objects.create(
                title=title,
                description=description,
                project=project,
                leader = leader,
                created_by=created_by,
                updated_by=updated_by,
                created_at=timezone.now(),
                updated_at=timezone.now(),
            )

            # Adding random employees to the team
            sample_size = random.randint(1, min(5, len(employees)))
            team.employees.set(random.sample(list(employees), sample_size))

            self.stdout.write(self.style.SUCCESS(f'Team "{team.title}" created successfully'))
