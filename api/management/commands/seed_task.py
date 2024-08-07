
from django.core.management.base import BaseCommand
from api.Tasks.model import Task
from api.Project.model import Project
from api.Status.model import Status
from faker import Faker
import random
from api.Employee.model import Employee
from api.Team.model import Team
from django.contrib.auth.models import User

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Tasks model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Tasks entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        # Ensure there are enough Project and Status instances
        projects = list(Project.objects.all())
        statuses = list(Status.objects.all())
        employees = list(Employee.objects.all())
        teams = list(Team.objects.all())
        users = list(User.objects.all())

        if not employees:
            self.stdout.write(self.style.ERROR('No Employee instances available.'))
            return

        if not projects:
            self.stdout.write(self.style.ERROR('No Project instances available.'))
            return
        
        if not statuses:
            self.stdout.write(self.style.ERROR('No Status instances available.'))
            return
        
        if not teams:
            self.stdout.write(self.style.ERROR('No team instances available.'))
            return
        
        if not users:
            self.stdout.write(self.style.ERROR('No user instances available.'))
            return

        for _ in range(n):
            project = random.choice(projects)
            status = random.choice(statuses)

            task = Task.objects.create(
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                project=project,
                tags=random.choice(['coding', 'testing', 'development']),
                status=status,
                owner=random.choice(employees),
                assignee=random.choice(employees),
                team = random.choice(teams),
                comment=fake.text(max_nb_chars=200),
                priority=random.choice(['high', 'medium', 'low']),
                due_Date=fake.future_date(end_date="+30d"),
                created_by=random.choice(users),
                updated_by=random.choice(users),
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created Task: {task.title}'))
