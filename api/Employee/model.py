from django.db import models
from api.Company.model import Company
# from api.Position.model import Position
from django.contrib.auth.models import User, Group, Permission
import uuid
from django.core.mail import send_mail
from django.conf import settings
import secrets
import string
from django.core.mail import BadHeaderError

class Employee(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100,unique=True)
    email=models.EmailField(max_length=50)
    phone=models.CharField(max_length=10)
    about=models.TextField()
    # position=models.ForeignKey(Position, on_delete=models.CASCADE, related_name='employee_position_fk')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employee_company_fk')
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='employee_user_fk', null=True, blank=True)

    def __str__(self):
        return self.name
    
    def generate_random_password(self, length=12):
        """Generate a secure random password."""
        characters = string.ascii_letters + string.digits + string.punctuation
        return ''.join(secrets.choice(characters) for _ in range(length))

    def save(self, *args, **kwargs):
        # Initialize the random_password variable
        random_password = None

        # Check if the user is not set and create a default user
        if self.user is None:
            # Generate a random password
            random_password = self.generate_random_password()

            # Create a new user with the random password
            new_user = User.objects.create(username=self.name, email=self.email)
            new_user.set_password(random_password)

            # Check if the 'employee' group exists
            group_name = 'employee'
            group, created = Group.objects.get_or_create(name=group_name)

            # If the group was created, assign the permissions
            if created:
                codenames = [
                    'view_company', 'change_subtask', 'view_status', 'view_project', 'view_subtask', 'view_task', 
                    'change_task', 'view_team', 'view_group', 'view_user', 'view_address', 'delete_comment',
                    'view_comment', 'change_comment', 'add_comment', 'view_employee', 'view_position',
                ]

                for codename in codenames:
                    try:
                        permission = Permission.objects.get(codename=codename)
                        group.permissions.add(permission)
                    except Permission.DoesNotExist:
                        pass

            # Assign the group to the user
            new_user.groups.add(group)
            new_user.save()

            # Assign the user to the employee
            self.user = new_user

        # Call the real save() method
        super().save(*args, **kwargs)

        # Send email to the newly created user with the random password if the user was just created
        if random_password:
            subject = 'Welcome to the Company'
            message = f"""
            Hi {self.name},

            Welcome to the company! Your account has been created successfully.

            Here are your login details:
            User Id: {self.user.username}
            Password: {random_password}

            You can log in using this username and the provided password. We recommend changing your password after logging in.

            Best regards,
            Company Team
            """
            recipient_list = [self.email]

            try:
                send_mail(
                    subject=subject,
                    message=message,
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=recipient_list,
                    fail_silently=False,
                )
            except BadHeaderError:
                print("Invalid header found.")
            except Exception as e:
                print(f"An error occurred: {e}")
