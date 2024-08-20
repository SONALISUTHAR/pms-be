# api/Employee/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group, Permission
from api.Employee.model import Employee
from api.Position.model import Position
from api.Address.model import Address

@receiver(post_save, sender=Employee)
def create_user_for_employee(sender, instance, created, **kwargs):
    if created:
        # Use lowercase for the group name
        group_name = 'employee'
        group, created = Group.objects.get_or_create(name=group_name)

        if created:
            # Assign permissions to the 'employee' group
            permissions = [
                36, 68, 44, 48, 40, 56, 49, 50, 51, 52, 61, 62, 63, 64, 57, 58, 59, 60,
                72, 76, 12, 16, 80
            ]
            for perm_id in permissions:
                perm = Permission.objects.get(id=perm_id)
                group.permissions.add(perm)
            group.save()

        # Create a User and assign to 'employee' group
        user = User.objects.create_user(
            username = f'{instance.name.replace(" ", "_").lower()}_user',
            password='Welcome@1', 
        )
        user.groups.add(group)
        user.save()

        # Update the Employee instance with the created user
        instance.user = user
        instance.save()
