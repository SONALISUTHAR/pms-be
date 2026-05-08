from api.ActivityLog.model import ActivityLog


def log_activity(user, action, instance, changes=None):
    ActivityLog.objects.create(
        user=user,
        action=action,
        model_name=instance.__class__.__name__,
        object_id=str(instance.pk),
        object_repr=str(instance),
        changes=changes,
    )
