# api/Project/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from api.Project.model import Project
from api.Team.model import Team
import re

@receiver(post_save, sender=Project)
def create_team_for_project(sender, instance, created, **kwargs):
    if created:
        title_parts = re.split(r'[\s,-]', instance.title)
        first_word = title_parts[0]
        team_title = f"{first_word} - General Team" if len(title_parts) > 1 else f"{instance.title} - General Team"
        # Create the Team instance
        team = Team.objects.create(
            title=team_title,
            description="General team description",
            project=instance,
            leader=instance.manager,
            created_by=instance.created_by,
            updated_by=instance.created_by,
        )
        
        # Add the manager to the employees list
        if instance.manager:
            team.employees.add(instance.manager)
