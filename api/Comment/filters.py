import django_filters
from api.Comment.model import Comment

class CommentFilter(django_filters.FilterSet):
    title       = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    task        = django_filters.UUIDFilter(field_name='task__id')
    subtask     = django_filters.UUIDFilter(field_name='subtask__id')
    project     = django_filters.UUIDFilter(field_name='project__id')

    class Meta:
        model  = Comment
        fields = ['title', 'description', 'task', 'subtask', 'project']
