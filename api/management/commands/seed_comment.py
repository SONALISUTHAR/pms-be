
import random
import uuid
from django.core.management.base import BaseCommand
from faker import Faker
from api.Comment.model import Comment
from api.Employee.model import Employee

class Command(BaseCommand):
    help = 'Seed the Comment model with n records'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of comments to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        faker = Faker()

        employees = list(Employee.objects.all())
        if not employees:
            self.stdout.write(self.style.ERROR('No employees found in the database. Please add employees first.'))
            return

        for _ in range(n):
            comment = Comment(
                id=uuid.uuid4(),
                title=faker.sentence(nb_words=5),
                description=faker.text(max_nb_chars=100),
                tages=faker.word(),
                employeeId=random.choice(employees)
            )
            comment.save()

        self.stdout.write(self.style.SUCCESS(f'Successfully created {n} comments.'))


