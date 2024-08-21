# api/Company/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group, Permission
from api.Company.model import Company
from api.Employee.model import Employee
from api.Position.model import Position
from api.Address.model import Address

@receiver(post_save, sender=Company)
def create_user_and_employee(sender, instance, created, **kwargs):
    if created:
        # Use lowercase for the group name
        group_name = 'backoffice'
        group, group_created = Group.objects.get_or_create(name=group_name)

        if group_created:
            # Assign permissions to the 'backoffice' group
            permissions = [33, 34, 35, 36, 65, 66, 67, 68, 44, 45, 46, 47, 48, 37, 38, 39, 40, 53, 54, 55, 56, 49, 50, 51, 52, 61, 63, 64, 57, 58, 59, 60, 69, 70, 71, 72, 12, 13, 14, 15, 16]
            for perm_id in permissions:
                perm = Permission.objects.get(id=perm_id)
                group.permissions.add(perm)
            group.save()

        # Create a User and assign to 'backoffice' group
        user = User.objects.create_user(
            username=f'{instance.name.lower()}_admin',
            password='Welcome@1',
        )
        user.groups.add(group)
        user.save()

        # Create an Employee instance
        address = instance.address
        position, _ = Position.objects.get_or_create(title='CompanyManager')

        Employee.objects.create(
            name=f'{instance.name}_user',
            email=f'{instance.name.lower()}@example.com',
            address=address,
            phone='1234567890',
            about=f'{instance.name} Manager',
            position=position,
            company=instance,
            user=user
        )
