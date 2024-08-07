from django.core.management.base import BaseCommand
from api.Subtasks.model import Subtask
from api.Tasks.model import Task
from api.Project.model import Project
import uuid
from faker import Faker
import random
from api.Employee.model import Employee
from api.Status.model import Status
from django.contrib.auth.models import User

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Subtasks model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Subtasks entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        employees = list(Employee.objects.all())
        tasks = list(Task.objects.all())
        projects = list(Project.objects.all())
        statuses = list(Status.objects.all())
        users = list(User.objects.all())


        if not employees:
            self.stdout.write(self.style.ERROR('No Employee instances available.'))
            return

    
        if not tasks:
            self.stdout.write(self.style.ERROR('No Tasks instances available.'))
            return
        
        if not projects:
            self.stdout.write(self.style.ERROR('No Project instances available.'))
            return
        
        if not statuses:
            self.stdout.write(self.style.ERROR('No Status instances available.'))
            return
        
        if not users:
            self.stdout.write(self.style.ERROR('No user instances available.'))
            return


        for _ in range(n):
            task = random.choice(tasks)
            project = random.choice(projects)
            status = random.choice(statuses)
           

            subtask = Subtask.objects.create(
                id=uuid.uuid4(),
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                project=project,
                status=status,
                owner=random.choice(employees),
                assignee=random.choice(employees),
                tasks=task,
                created_by=random.choice(users),
                updated_by=random.choice(users),
            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created Subtask: {subtask.id}'))
