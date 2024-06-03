# # your_app/management/commands/seed_comment.py

# import uuid
# from faker import Faker
# from django.core.management.base import BaseCommand
# from api.comment.model import comment  # Enure the model import is correct

# class Command(BaseCommand):
#     help = 'Seed the database with comment data.'

#     def add_arguments(self, parser):
#         parser.add_argument('n', type=int, help='The number of comments to create')

#     def handle(self, *args, **kwargs):
#         n = kwargs['n']
#         fake = Faker()
        
#         for _ in range(n):
#             comment_data = {
#                 "title": fake.sentence(nb_words=4),
#                 "description": fake.text(max_nb_chars=100),
#                 "tages": ', '.join(fake.words(nb=3)),  # Use 'tags' if that's what you mean
#             }

#             comment_obj, created = comment.objects.get_or_create(
#                 id=uuid.uuid4(),
#                 defaults=comment_data
#             )
#             if created:
#                 self.stdout.write(self.style.SUCCESS(f'Successfully created comment: {comment_obj.title}'))
#             else:
#                 self.stdout.write(self.style.WARNING(f'Comment already exists: {comment_obj.title}'))

# comments/management/commands/seed_comments.py
import random
import string
from django.core.management.base import BaseCommand
from api.comment.model import comment  # Enure this path is correct for your models
from django.utils.crypto import get_random_string

class Command(BaseCommand):
    help = 'Seed the database with random comments'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='Indicates the number of comments to be created')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        for _ in range(n):
            comment.objects.create(
                title=self._generate_random_string(80),
                description=self._generate_random_string(100),
                tages=self._generate_random_string(70)
            )
        self.stdout.write(self.style.SUCCESS(f'Successfully created {n} comments.'))

    def _generate_random_string(self, length):
        letters = string.ascii_letters + string.digits
        return ''.join(random.choice(letters) for i in range(length))

