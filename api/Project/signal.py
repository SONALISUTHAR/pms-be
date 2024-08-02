# signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from api.Project.model import Project
from api.Team.model import Team

@receiver(post_save, sender=Project)
def create_team_for_project(sender, instance, created, **kwargs):
    if created:
        team = Team.objects.create(
            title="General team",
            description="General team description",
            project=instance,
            leader=instance.created_by,
            created_by=instance.created_by,
            updated_by=instance.created_by
        )
        team.employees.add(instance.manager)
