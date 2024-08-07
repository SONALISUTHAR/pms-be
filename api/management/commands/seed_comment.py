from django.core.management.base import BaseCommand
from api.Comment.model import Comment
from api.Employee.model import Employee 
from api.Tasks.model import Task
from api.Subtasks.model import Subtask
from django.contrib.auth.models import User
from faker import Faker
import random
import uuid

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Comment model with n records'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of comments to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        employees = list(Employee.objects.all())
        tasks = list(Task.objects.all())
        subtasks = list(Subtask.objects.all())
        users = list(User.objects.all())


        if not employees:
            self.stdout.write(self.style.ERROR('No Employee instances available.'))
            return
        
        if not tasks:
            self.stdout.write(self.style.ERROR('No task instances available.'))
            return
        
        if not subtasks:
            self.stdout.write(self.style.ERROR('No subtask instances available.'))
            return
        
        if not users:
            self.stdout.write(self.style.ERROR('No user instances available.'))
            return
        

        for _ in range(n):
            comment = Comment.objects.create(
                id=uuid.uuid4(),
                title=fake.sentence(nb_words=5),
                description=fake.text(max_nb_chars=100),
                task = random.choice(tasks),
                subtask = random.choice(subtasks),
                created_at=fake.date_time_this_decade(),
                updated_at=fake.date_time_this_decade(),
                created_by=random.choice(users),
                updated_by=random.choice(users),
                timestamp=fake.date_time_this_decade()
            )
            self.stdout.write(self.style.SUCCESS(f'Successfully created Comment: {comment.title}'))
