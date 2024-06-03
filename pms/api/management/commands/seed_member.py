# # yourapp/management/commands/seed_members.py

# from django.core.management.base import BaseCommand
# from faker import Faker
# from api.status.model import status
# from api.member.model import member as np
# import random
# import uuid

# class Command(BaseCommand):
#     help = 'Seed the database with n members'

#     def add_arguments(self, parser):
#         parser.add_argument('n', type=int, help='The number of members to seed')

#     def handle(self, *args, **kwargs):
#         n = kwargs['n']
#         fake = Faker()
#         statuses = list(status.objects.all())

#         for _ in range(n):
#             member = np(
#                 id=uuid.uuid4(),
#                 name=fake.name(),
#                 email=fake.email(),
#                 roles=random.choice(statuses),
#                 groups=fake.word(),
#                 shared=fake.word(),
#                 current_rate=random.randint(50, 500),
#                 phone_number=fake.random_number(digits=10, fix_len=True)
#             )
#             member.save()

#         self.stdout.write(self.style.SUCCESS(f'Successfully seeded {n} members'))
