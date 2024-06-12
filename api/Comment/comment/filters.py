import django_filters
from api.Comment.model import Comment

class CommentFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    employee = django_filters.CharFilter(field_name='employee__name', lookup_expr='icontains')

    class Meta:
        model = Comment
        fields = ['title', 'description', 'employee']
