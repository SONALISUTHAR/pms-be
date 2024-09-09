# api/Company/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group, Permission
from api.Company.model import Company
from api.Employee.model import Employee
from api.Position.model import Position
from api.Address.model import Address

# @receiver(post_save, sender=Company)
# def create_user_and_employee(sender, instance, created, **kwargs):
#     if created:
#         # Use lowercase for the group name
#         group_name = 'backoffice'
#         group, group_created = Group.objects.get_or_create(name=group_name)

#         if group_created:
#             # Assign permissions to the 'backoffice' group
#             permissions = [8, 33, 34, 35, 36, 65, 66, 67, 68, 44, 45, 46, 47, 48, 37, 38, 39, 40, 41, 42, 43, 44, 53, 54, 55, 56, 49, 50, 51, 52, 61, 62, 63, 64, 57, 58, 59, 60, 69, 70, 71, 72, 9, 10, 11, 12, 13, 14, 15, 16]
#             for perm_id in permissions:
#                 perm = Permission.objects.get(id=perm_id)
#                 group.permissions.add(perm)
#             group.save()

#         # Create a User and assign to 'backoffice' group
#         user = User.objects.create_user(
#             username=f'{instance.name.lower()}_admin',
#             password='Welcome@1',
#         )
#         user.groups.add(group)
#         user.save()

#         # Create an Employee instance
#         position, _ = Position.objects.get_or_create(title='CompanyManager')

#         Employee.objects.create(
#             name=f'{instance.name}_admin',
#             email=f'{instance.name.lower()}@example.com',
#             phone='1234567890',
#             about=f'{instance.name} Manager',
#             position=position,
#             company=instance,
#             user=user
#         )




@receiver(post_save, sender=Company)
def create_user_and_employee(sender, instance, created, **kwargs):
    if created:
        # Define group and permission data
        groups_permissions = {
            'backoffice': [
                'add_address', 'change_address', 'delete_address', 'view_address',
                'add_comment', 'change_comment', 'delete_comment', 'view_comment',
                'change_company', 'view_company',
                'add_employee', 'change_employee', 'delete_employee', 'view_employee',
                'add_position', 'change_position', 'delete_position', 'view_position',
                'add_project', 'change_project', 'delete_project', 'view_project',
                'add_status', 'change_status', 'delete_status', 'view_status',
                'add_subtask', 'change_subtask', 'delete_subtask', 'view_subtask',
                'add_task', 'change_task', 'delete_task', 'view_task',
                'add_team', 'change_team', 'delete_team', 'view_team',
                'add_group', 'change_group', 'delete_group', 'view_group',
                'add_user', 'change_user', 'delete_user', 'view_user',
                'add_notification', 'change_notification', 'delete_notification', 'view_notification',
                'view_permission',
            ],
            'projectManager': [
                'view_address', 'add_comment', 'change_comment', 'delete_comment', 'view_comment',
                'change_company', 'view_employee', 'view_position', 'change_project', 'view_project',
                'view_status', 'add_subtask', 'change_subtask', 'delete_subtask', 'view_subtask',
                'add_task', 'change_task', 'delete_task', 'view_task',
                'add_team', 'change_team', 'delete_team', 'view_team',
                'view_group', 'view_user', 'view_notification'
            ],
            'teamLeader': [
                'view_project', 'view_address', 'add_comment', 'change_comment', 'delete_comment', 'view_comment',
                'view_company', 'view_employee', 'view_position', 'view_status',
                'add_subtask', 'change_subtask', 'delete_subtask', 'view_subtask',
                'add_task', 'change_task', 'delete_task', 'view_task',
                'change_team', 'view_team',
                'view_group', 'view_user', 'view_notification'
            ]
        }

        # Create or get groups and assign permissions
        for group_name, codenames in groups_permissions.items():
            group, group_created = Group.objects.get_or_create(name=group_name)

            if group_created:
                # Assign permissions to the group
                for codename in codenames:
                    try:
                        perm = Permission.objects.get(codename=codename)
                        group.permissions.add(perm)
                    except Permission.DoesNotExist:
                        pass
                group.save()

        # Create a User and assign to 'backoffice' group
        backoffice_group = Group.objects.get(name='backoffice')
        user = User.objects.create_user(
            username=f'{instance.name.lower()}_admin',
            password='Welcome@1',
        )
        user.groups.add(backoffice_group)
        user.save()

        # Create an Employee instance
        position, _ = Position.objects.get_or_create(title='CompanyManager')

        Employee.objects.create(
            name=f'{instance.name}_admin',
            email=f'{instance.name.lower()}@example.com',
            phone='1234567890',
            about=f'{instance.name} Manager',
            position=position,
            company=instance,
            user=user
        )
