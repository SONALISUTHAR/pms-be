
from django.core.management.base import BaseCommand
from api.Subtasks.model import Subtasks  # Adjust the import to match the actual location of your model
from api.Tasks.model import Tasks
from api.Project.model import Project
import uuid
from faker import Faker
import random
from api.Employee.model import Employee

fake = Faker()

class Command(BaseCommand):
    help = 'Seed the Subtasks model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of Subtasks entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']

        employees = list(Employee.objects.all())

        if not employees:
            self.stdout.write(self.style.ERROR('No Employee instances available.'))
            return

        # Ensure there are enough Tasks and Project instances
        tasks = list(Tasks.objects.all())
        projects = list(Project.objects.all())

        if not tasks:
            self.stdout.write(self.style.ERROR('No Tasks instances available.'))
            return
        
        if not projects:
            self.stdout.write(self.style.ERROR('No Project instances available.'))
            return

        tags_choices = ['ontrack', 'offtrack', 'hold', 'done']

        for _ in range(n):
            task = random.choice(tasks)
            project = random.choice(projects)

            subtask = Subtasks.objects.create(
                id=uuid.uuid4(),
                title=fake.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                project=project,
                status=fake.random_element(elements=['Pending', 'Ongoing', 'Completed']),
                #status=fake.word(ext_word_list=['pending', 'in_progress', 'completed', 'on_hold']),
                owner=fake.name(),
                assignee=fake.first_name()[:15],  # Ensure the assignee name does not exceed 15 characters
                comment=fake.text(max_nb_chars=200),
                tasks=task,
                created_by=random.choice(employees),
                updated_by=random.choice(employees),

            )

            self.stdout.write(self.style.SUCCESS(f'Successfully created Subtask: {subtask.id}'))


