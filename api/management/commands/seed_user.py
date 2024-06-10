import uuid
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from faker import Faker

class Command(BaseCommand):
    help = 'Seed the User model with initial data'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Number of User entries to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        fake = Faker()

        for _ in range(n):
            username = f'user_{uuid.uuid4().hex[:6]}'  # Generate a unique username
            first_name = fake.user_name()
            last_name = fake.user_name()
            email = f'{username}@example.com'  # Generate a corresponding email
            # password = User.objects.make_random_password()  # Generate a random password
            password = "Welcome@1"

            # Create the user instance
            user = User.objects.create_user(
                username=username, 
                first_name=first_name, 
                last_name=last_name,
                email=email, 
                password=password
                )
            self.stdout.write(self.style.SUCCESS(f'Successfully created User: {user.username}'))
