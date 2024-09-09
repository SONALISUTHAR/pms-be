from django.db import models
from api.Company.model import Company
from api.Position.model import Position
from django.contrib.auth.models import User, Group, Permission
import uuid

class Employee(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100,unique=True)
    email=models.EmailField(max_length=50)
    phone=models.CharField(max_length=10)
    about=models.TextField()
    position=models.ForeignKey(Position, on_delete=models.CASCADE, related_name='employee_position_fk')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employee_company_fk')
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='employee_user_fk', null=True, blank=True)  # Make user field optional

    def __str__(self):
        return self.name

    # def save(self, *args, **kwargs):
    #     # Check if user is not set and create a default user
    #     if self.user is None:
    #         # Create a new user
    #         new_user = User.objects.create(username=self.name, email=self.email)
            
    #         # Set the user's password
    #         new_user.set_password('Welcome@1')

    #         # Check if the 'employee' group exists
    #         group_name = 'employee'
    #         group, created = Group.objects.get_or_create(name=group_name)

    #         # If the group was created, assign the permissions
    #         if created:
    #             permissions = [
    #                 36, 68, 69, 70, 71, 72, 66, 44, 48, 40, 56, 52, 62, 64, 57, 58, 59, 60,
    #                 76, 12, 16, 80
    #             ]
                
    #             for perm_id in permissions:
    #                 try:
    #                     permission = Permission.objects.get(id=perm_id)
    #                     group.permissions.add(permission)
    #                 except Permission.DoesNotExist:
    #                     pass

    #         # Assign the group to the user
    #         new_user.groups.add(group)
    #         new_user.save()

    #         # Assign the user to the employee
    #         self.user = new_user

    #     # Call the real save() method
    #     super().save(*args, **kwargs)


    def save(self, *args, **kwargs):
    # Check if user is not set and create a default user
        if self.user is None:
            # Create a new user
            new_user = User.objects.create(username=self.name, email=self.email)
            
            # Set the user's password
            new_user.set_password('Welcome@1')

            # Check if the 'employee' group exists
            group_name = 'employee'
            group, created = Group.objects.get_or_create(name=group_name)

            # If the group was created, assign the permissions
            if created:
                codenames = [
                    'view_company','change_subtask','view_status','view_project','view_subtask','view_task','change_task','view_team','view_group','view_user','view_address','delete_comment',
                    'view_comment','change_comment','add_comment','view_employee','view_position',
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