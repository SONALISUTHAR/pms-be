from rest_framework.viewsets import ModelViewSet
from api.Comment.model import Comment
from api.Comment.serializer import CommentSerializer
from api.Comment.filters import CommentFilter
from api.permissions import CustomPermission
from notifications.models import Notification
from django.contrib.auth.models import User
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class CommentViewset(ModelViewSet):
    # oldest first so FE displays latest at bottom
    queryset = Comment.objects.all().order_by('timestamp')
    serializer_class = CommentSerializer
    permission_classes = [CustomPermission]

    filter_backends  = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class  = CommentFilter
    search_fields    = ['title', 'description']
    ordering_fields  = ['title', 'created_at']

    def perform_create(self, serializer):
        instance = serializer.save(
            created_by=self.request.user,
            updated_by=self.request.user,
        )

        # build context label
        if instance.project:
            context = f"project '{instance.project.title}'"
        elif instance.task:
            context = f"task '{instance.task.title}'"
        elif instance.subtask:
            context = f"subtask '{instance.subtask.title}'"
        else:
            context = "a comment"

        sender = self.request.user.username
        notified_ids = set()

        # 1. notify explicitly mentioned users
        for user in instance.mentions.all():
            if user != self.request.user:
                Notification.objects.create(
                    user=user,
                    message=f"@{sender} mentioned you in {context}: \"{instance.title}\"",
                )
                notified_ids.add(user.id)

        # 2. if text contains @admin — notify all superusers + backoffice + projectManager group users
        text = (instance.description or instance.title or '').lower()
        if '@admin' in text:
            admin_users = User.objects.filter(
                is_superuser=True
            ) | User.objects.filter(
                groups__name__in=['backoffice', 'projectManager']
            )
            for user in admin_users.distinct():
                if user != self.request.user and user.id not in notified_ids:
                    Notification.objects.create(
                        user=user,
                        message=f"Employee @{sender} mentioned @admin in {context}: \"{instance.title}\"",
                    )

    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)
