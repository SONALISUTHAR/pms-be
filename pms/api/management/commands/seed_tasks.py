# your_app/management/commands/seed_tasks.py

import random
from django.core.management.base import BaseCommand
from faker import Faker
from api.status.model import  Status

class Command(BaseCommand):
    help = 'Seed the database with tasks data'

    def handle(self, *args, **kwargs):
        fake = Faker()

        # Number of tasks to create
        num_tasks = 10  # You can adjust this as needed

        projects = Project.objects.all()
        statuses = Status.objects.all()

        for _ in range(num_tasks):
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

            task_obj, created = Tasks.objects.get_or_create(
                title=task_data['title'],
                project=project,
                status=status,
                defaults=task_data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created task: {task_obj.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Task already exists: {task_obj.title}'))
