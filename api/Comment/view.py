from rest_framework.viewsets import ModelViewSet
from api.Comment.model import Comment
from api.Comment.serializer import CommentSerializer
from api.permissions import CustomPermission
from api.Employee.model import Employee
from api.Project.model import Project
from django.db.models import Q
#filter
from api.Comment.filters import CommentFilter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class CommentViewset(ModelViewSet):
    queryset = Comment.objects.all().order_by("-timestamp")
    serializer_class = CommentSerializer
    permission_classes = [CustomPermission]

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = CommentFilter
    search_fields = ['title', 'description',]
    ordering_fields = ['title', 'description',]


    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all comments
            return Comment.objects.all()

        try:
            # Get the employee object related to the user
            employee = Employee.objects.get(user=user)
            user_groups = user.groups.values_list('name', flat=True)

            if 'backoffice' in user_groups:
                # Backoffice users can access all comments within their company
                return Comment.objects.filter(
                    Q(task__project__company=employee.company) |
                    Q(subtask__project__company=employee.company)
                ).distinct()

            else:
                # Other users can access only comments related to their projects
                projects = Project.objects.filter(
                    Q(manager=employee) |
                    Q(team_project_FK__employees=employee) |
                    Q(team_project_FK__leader=employee)
                ).distinct()

                return Comment.objects.filter(
                    Q(task__project__in=projects) |
                    Q(subtask__project__in=projects)
                ).distinct()

        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Comment.objects.none()