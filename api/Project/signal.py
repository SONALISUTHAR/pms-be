from django.db.models.signals import post_save
from django.dispatch import receiver
from api.Project.model import Project
from api.Team.model import Team
from api.Employee.model import Employee

@receiver(post_save, sender=Project)
def create_team_for_project(sender, instance, created, **kwargs):
    if created:
        # Retrieve or create Employee instances based on User instances
        leader_employee = Employee.objects.filter(user=instance.created_by).first()
        if not leader_employee:
            leader_employee = Employee.objects.create(
                user=instance.created_by,
                name=instance.created_by.username,  # Adjust as needed
                email=instance.created_by.email,
                # Set other necessary fields
            )
        
        # Create the Team instance
        team = Team.objects.create(
            title="General team",
            description="General team description",
            project=instance,
            leader=leader_employee,  # Correct type
            created_by=instance.created_by,  # This is a User instance
            updated_by=instance.created_by,  # This is a User instance
        )
        
        # Add the manager to the employees list
        if instance.manager:
            team.employees.add(instance.manager)
