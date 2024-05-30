# your_app/management/commands/seed_tasks.py

import random
from django.core.management.base import BaseCommand
from faker import Faker
from api.project.model import project as pd
from api.status.model import status as sd
from api.tasks.model import tasks  

class Command(BaseCommand):
    help = 'Seed the database with tasks data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='The number of tasks to create')

    def handle(self, *args, **kwargs):
        fake = Faker()
        n = kwargs['n']

        projects = pd.objects.all()
        statuses = sd.objects.all()

        if not projects.exists() or not statuses.exists():
            self.stdout.write(self.style.WARNING('No projects or statuses found. Please seed projects and statuses first.'))
            return

        for _ in range(n):
            project = random.choice(projects)
            status = random.choice(statuses)

            task_data = {
                'title': fake.sentence(nb_words=4),
                'description': fake.text(max_nb_chars=100),
                'project': project,
                'tags': random.choice(['coding', 'testing', 'development']),
                'status': status,
                'owner': fake.name(),
                'assignee': fake.first_name(),
                'comment': fake.text(max_nb_chars=200)
            }

            task_obj, created = tasks.objects.get_or_create(
                title=task_data['title'],
                defaults=task_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created task: {task_obj.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Task already exists: {task_obj.title}'))
