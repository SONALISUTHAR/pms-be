# your_app/management/commands/seed_tasks.py
import random
import string
from django.core.management.base import BaseCommand
from api.tasks.model import tasks
from api.project.model import project as pt
from api.status.model import status as ss
from django.utils.crypto import get_random_string

class Command(BaseCommand):
    help = 'Seed the database with random tasks'

    def add_arguments(self, parser):
        parser.add_argument('num_tasks', type=int, help='Indicates the number of tasks to be created')

    def handle(self, *args, **kwargs):
        num_tasks = kwargs['num_tasks']
        projects = pt.objects.all()
        statuses = ss.objects.all()

        if not projects.exists():
            self.stdout.write(self.style.WARNING('No projects found. Aborting seed.'))
            return

        if not statuses.exists():
            self.stdout.write(self.style.WARNING('No statuses found. Aborting seed.'))
            return

        for _ in range(num_tasks):
            project = random.choice(projects)
            status = random.choice(statuses)

            tasks.objects.create(
                title=get_random_string(10),
                description=get_random_string(50),
                project=project,
                tags=random.choice(['coding', 'testing', 'development']),
                status=status,
                owner=get_random_string(10),
                assignee=get_random_string(5),
                comment=get_random_string(100),
            )

        self.stdout.write(self.style.SUCCESS(f'Successfully created {num_tasks} tasks.'))
