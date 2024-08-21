# # api/signals.py
# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from django.contrib.auth.models import User, Group, Permission
# from api.Company.model import Company
# from api.Employee.model import Employee
# from api.Position.model import Position

# @receiver(post_save, sender=Company)
# @receiver(post_save, sender=Employee)
# def handle_user_and_employee(sender, instance, created, **kwargs):
#     if sender == Company:
#         if created:
#             # Handle Company creation
#             group_name = 'backoffice'
#             group, group_created = Group.objects.get_or_create(name=group_name)

#             if group_created:
#                 # Assign permissions to the 'backoffice' group
#                 permissions = [33, 34, 35, 36, 65, 66, 67, 68, 44, 45, 46, 47, 48, 37, 38, 39, 40, 53, 54, 55, 56, 49, 50, 51, 52, 61, 63, 64, 57, 58, 59, 60, 69, 70, 71, 72, 12, 16]
#                 for perm_id in permissions:
#                     perm = Permission.objects.get(id=perm_id)
#                     group.permissions.add(perm)
#                 group.save()

#             # Create a User and assign to 'backoffice' group
#             user, user_created = User.objects.get_or_create(
#                 username=f'{instance.name.lower()}_user',
#                 defaults={'password': 'Welcome@1'}
#             )
#             if user_created:
#                 user.groups.add(group)
#                 user.save()

#             # Create an Employee instance
#             address = instance.address
#             position, _ = Position.objects.get_or_create(title='CompanyManager')

#             Employee.objects.get_or_create(
#                 name=f'{instance.name}_admin',
#                 email=f'{instance.name.lower()}@example.com',
#                 address=address,
#                 phone='1234567890',
#                 about=f'{instance.name} Manager',
#                 position=position,
#                 company=instance,
#                 user=user
#             )

#     elif sender == Employee:
#         if created:
#             # Handle Employee creation
#             group_name = 'employee'
#             group, group_created = Group.objects.get_or_create(name=group_name)

#             if group_created:
#                 # Assign permissions to the 'employee' group
#                 permissions = [
#                     36, 68, 44, 48, 40, 56, 49, 50, 51, 52, 61, 62, 63, 64, 57, 58, 59, 60,
#                     72, 76, 12, 16, 80
#                 ]
#                 for perm_id in permissions:
#                     perm = Permission.objects.get(id=perm_id)
#                     group.permissions.add(perm)
#                 group.save()

#             # Only create a User if the Employee does not already have one
#             if not instance.user:
#                 username = f'{instance.name.replace(" ", "_").lower()}_user'
#                 user, user_created = User.objects.get_or_create(
#                     username=username,
#                     defaults={'password': 'Welcome@1'}
#                 )
#                 if user_created:
#                     user.groups.add(group)
#                     user.save()
                
#                 # Update the Employee instance with the created user
#                 instance.user = user
#                 instance.save()
