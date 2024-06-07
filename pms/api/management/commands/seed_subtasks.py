# api/management/commands/seed_subtasks.py

import uuid
from django.core.management.base import BaseCommand
from faker import Faker
from api.Tasks.model import Tasks 
from api.Subtasks.model import Subtasks 

class Command(BaseCommand):
    help = 'Seed the database with subtasks'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of subtasks to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        fake = Faker()

        task_objects = Tasks.objects.all()

        if not task_objects.exists():
            self.stdout.write(self.style.ERROR('No tasks found in the database.'))
            return

        for _ in range(n):
            task = fake.random_element(elements=task_objects)
            subtask = Subtasks.objects.create(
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
