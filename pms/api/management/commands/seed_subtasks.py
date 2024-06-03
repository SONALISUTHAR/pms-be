# api/management/commands/seed_subtasks.py

import uuid
from django.core.management.base import BaseCommand
from faker import Faker
from api.tasks.model import tasks  # Adjust the import as per your actual tasks model location
from api.subtasks.model import subtasks  # Adjust the import as per your actual subtasks model location

class Command(BaseCommand):
    help = 'Seed the database with subtasks'

    def add_arguments(self, parser):
        parser.add_argument('num', type=int, help='Indicates the number of subtasks to be created')

    def handle(self, *args, **kwargs):
        num = kwargs['num']
        fake = Faker()

        task_objects = tasks.objects.all()

        if not task_objects.exists():
            self.stdout.write(self.style.ERROR('No tasks found in the database.'))
            return

        for _ in range(num):
            task = fake.random_element(elements=task_objects)
            subtask = subtasks.objects.create(
                id=uuid.uuid4(),
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                project=fake.word(),
                tags=fake.random_element(elements=['ontrack', 'offtrack', 'hold', 'done']),
                status=fake.word(),
                owner=fake.name(),
                assignee=fake.user_name(),
                comment=fake.text(max_nb_chars=200),
                tasks=task
            )
            self.stdout.write(self.style.SUCCESS(f'Subtask "{subtask.title}" created.'))
