# your_app/management/commands/seed_subtasks.py
import random
import string
from django.core.management.base import BaseCommand
from api.subtasks.model import subtasks
from api.tasks.model import tasks as ts
from django.utils.crypto import get_random_string

class Command(BaseCommand):
    help = 'Seed the database with random subtasks'

    def add_arguments(self, parser):
        parser.add_argument('num_subtasks', type=int, help='Indicates the number of subtasks to be created')

    def handle(self, *args, **kwargs):
        num_subtasks = kwargs['num_subtasks']
        tasks = ts.objects.all()

        for _ in range(num_subtasks):
            task = random.choice(tasks)

            subtasks.objects.create(
                title=get_random_string(10),
                description=get_random_string(50),
                project=get_random_string(20),  # Change this to match your project field type
                tags=random.choice(['ontrack', 'offtrack', 'hold', 'done']),
                status=get_random_string(20),  # Change this to match your status field type
                owner=get_random_string(10),
                assignee=get_random_string(5),
                comment=get_random_string(100),
                tasks=task,
            )

        self.stdout.write(self.style.SUCCESS(f'Successfully created {num_subtasks} subtasks.'))
