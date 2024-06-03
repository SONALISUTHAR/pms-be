# api/management/commands/seed_tasks.py

import uuid
from django.core.management.base import BaseCommand
from faker import Faker
from api.project.model import project as pd # Adjust the import as per your actual project model location
from api.status.model import status as ss # Adjust the import as per your actual status model location
from api.tasks.model import tasks as tk # Adjust the import as per your actual tasks model location

class Command(BaseCommand):
    help = 'Seed the database with tasks'

    def add_arguments(self, parser):
        parser.add_argument('num', type=int, help='Indicates the number of tasks to be created')

    def handle(self, *args, **kwargs):
        num = kwargs['num']
        fake = Faker()

        projects = pd.objects.all()
        statuses = ss.objects.all()

        if not projects.exists():
            self.stdout.write(self.style.ERROR('No projects found in the database.'))
            return

        if not statuses.exists():
            self.stdout.write(self.style.ERROR('No statuses found in the database.'))
            return

        for _ in range(num):
            project = fake.random_element(elements=projects)
            status = fake.random_element(elements=statuses)
            task = tk.objects.create(
                id=uuid.uuid4(),
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                project=project,
                tags=fake.random_element(elements=[('coding', 'coding'), ('testing', 'testing'), ('development', 'development')]),
                status=status,
                owner=fake.name(),
                assignee=fake.user_name(),
                comment=fake.text(max_nb_chars=200)
            )
            self.stdout.write(self.style.SUCCESS(f'Task "{task.title}" created.'))
