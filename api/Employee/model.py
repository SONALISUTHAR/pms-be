from django.db import models
from api.Company.model import Company
from api.Address.model import Address
from api.Position.model import Position
from django.contrib.auth.models import User, Group, Permission
import uuid

class Employee(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100,unique=True)
    email=models.EmailField(max_length=50)
    address=models.ForeignKey(Address,on_delete=models.CASCADE, related_name='employee_address_fk')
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
    #     if not self.pk:  # Only on creation
    #         # Create the group and user if this is a new employee
    #         group_name = 'employee'
    #         group, group_created = Group.objects.get_or_create(name=group_name)

    #         if group_created:
    #             permissions = [
    #                 36, 68, 44, 48, 40, 56, 49, 50, 51, 52, 61, 62, 63, 64, 57, 58, 59, 60,
    #                 72, 76, 12, 16, 80
    #             ]
    #             for perm_id in permissions:
    #                 perm = Permission.objects.get(id=perm_id)
    #                 group.permissions.add(perm)
    #             group.save()

    #         user = User.objects.create_user(
    #             username=f'{self.name.replace(" ", "_").lower()}_user',
    #             password='Welcome@1',
    #         )
    #         user.groups.add(group)
    #         user.save()

    #         self.user = user  # Assign the created user to the employee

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
                permissions = [
                    36, 68, 44, 48, 40, 56, 49, 50, 51, 52, 61, 62, 63, 64, 57, 58, 59, 60,
                    72, 76, 12, 16, 80
                ]
                
                for perm_id in permissions:
                    try:
                        permission = Permission.objects.get(id=perm_id)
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