# api/management/commands/seed_tasks.py

import uuid
from django.core.management.base import BaseCommand
from faker import Faker
from api.Project.model import Project as pd 
from api.Status.model import Status as ss 
from api.Tasks.model import Tasks as tk 

class Command(BaseCommand):
    help = 'Seed the database with tasks'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of tasks to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        fake = Faker()

        projects = pd.objects.all()
        statuses = ss.objects.all()

        if not projects.exists():
            self.stdout.write(self.style.ERROR('No projects found in the database.'))
            return

        if not statuses.exists():
            self.stdout.write(self.style.ERROR('No statuses found in the database.'))
            return

        for _ in range(n):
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
