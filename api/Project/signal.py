# api/Project/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from api.Project.model import Project
from api.Team.model import Team

@receiver(post_save, sender=Project)
def create_team_for_project(sender, instance, created, **kwargs):
    if created:
        # Create the Team instance
        team = Team.objects.create(
            title="General Team",
            description="General team description",
            project=instance,
            leader=instance.manager,  # Set the manager as the leader
            created_by=instance.created_by,  # This is a User instance
            updated_by=instance.created_by,  # This is a User instance
        )
        
        # Add the manager to the employees list
        if instance.manager:
            team.employees.add(instance.manager)
