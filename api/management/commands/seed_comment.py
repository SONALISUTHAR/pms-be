from django.core.management.base import BaseCommand
from api.Comment.model import Comment  # Adjust the import to match the actual location of your model
from api.Employee.model import Employee  # Adjust the import to match the actual location of your model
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

        if not employees:
            self.stdout.write(self.style.ERROR('No Employee instances available.'))
            return

        for _ in range(n):
            comment = Comment.objects.create(
                id=uuid.uuid4(),  # Ensure you generate a proper UUID
                title=fake.sentence(nb_words=5),
                description=fake.text(max_nb_chars=100),
                employee=random.choice(employees),
                created_at=fake.date_time_this_decade(),
                updated_at=fake.date_time_this_decade(),
                created_by=random.choice(employees),
                updated_by=random.choice(employees),
                timestamp=fake.date_time_this_decade()
            )
            self.stdout.write(self.style.SUCCESS(f'Successfully created Comment: {comment.title}'))
