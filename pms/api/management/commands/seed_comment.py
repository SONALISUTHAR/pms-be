# your_app/management/commands/seed_comment.py

import uuid
from faker import Faker
from django.core.management.base import BaseCommand
from api.comment.model import comment  # Ensure the model import is correct

class Command(BaseCommand):
    help = 'Seed the database with comment data.'

    def add_arguments(self, parser):
        parser.add_argument('n', type=int, help='The number of comments to create')

    def handle(self, *args, **kwargs):
        n = kwargs['n']
        fake = Faker()
        
        for _ in range(n):
            comment_data = {
                "title": fake.sentence(nb_words=4),
                "description": fake.text(max_nb_chars=100),
                "tages": ', '.join(fake.words(nb=3)),  # Use 'tags' if that's what you mean
            }

            comment_obj, created = comment.objects.get_or_create(
                id=uuid.uuid4(),
                defaults=comment_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created comment: {comment_obj.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Comment already exists: {comment_obj.title}'))
