from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group, Permission
from django.core.mail import send_mail
from django.conf import settings
from api.Company.model import Company
from api.Employee.model import Employee
import random
import secrets
import string


# Function to generate a random password
def generate_random_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))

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
                'change_company', 'view_employee', 'change_project', 'view_project',
                'view_status', 'add_subtask', 'change_subtask', 'delete_subtask', 'view_subtask',
                'add_task', 'change_task', 'delete_task', 'view_task',
                'add_team', 'change_team', 'delete_team', 'view_team',
                'view_group', 'view_user', 'view_notification'
            ],
            'teamLeader': [
                'view_project', 'view_address', 'add_comment', 'change_comment', 'delete_comment', 'view_comment',
                'view_company', 'view_employee', 'view_status',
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
        company_name_prefix = instance.name[:3].lower()
        random_number = random.randint(100, 999)

        # Create the username
        username = f'{company_name_prefix}_admin{random_number}'
        # password = 'Welcome@1'
        password = generate_random_password()

        # Create the user, using company's contact_person as first name and contact_email as email
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=instance.contact_person,
            email=instance.contact_email
        )
        user.groups.add(backoffice_group)
        user.save()

        # Create an Employee instance, using contact_email and contact_phone for Employee
        Employee.objects.create(
            name=f'{company_name_prefix}_admin{random_number}',
            email=instance.contact_email,
            phone=instance.contact_phone,
            about=f'{instance.name} Admin',
            company=instance,
            user=user
        )

        # Send email to the newly created user
        subject = 'Your account has been created'
        message = f"""
        Hello {instance.contact_person},

        Your company account has been created. Here are your login details:
        
        User Id: {user.email}
        Password: {password}

        You can log in and change your password after your first login.

        Regards,
        Your Company Team
        """
        recipient_list = [instance.contact_email]

        send_mail(
            subject=subject,
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=recipient_list,
            fail_silently=False,
        )
