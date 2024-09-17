# from rest_framework.viewsets import ModelViewSet
# from api.Position.model import Position
# from api.Position.serializer import PositionSerializer
# #filter
# from rest_framework import filters
# from django_filters.rest_framework import DjangoFilterBackend
# from api.Position.filters import PositionFilter
# from api.permissions import CustomPermission
# from rest_framework.exceptions import PermissionDenied

# class PositionViewset(ModelViewSet):
#     queryset = Position.objects.all().order_by("-timestamp")
#     serializer_class = PositionSerializer
#     permission_classes = [CustomPermission]
    

#     #filter
#     filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
#     filterset_class = PositionFilter
#     search_fields = ['title', 'description']
#     ordering_fields = ['title', 'description']


#     def get_queryset(self):
#         user = self.request.user

#         if user.is_superuser:
#             # Superuser can access all positions
#             return Position.objects.all().order_by("-timestamp")

#         # Check if the user belongs to the 'backoffice' group
#         if user.groups.filter(name='backoffice').exists():
#             # Backoffice users can access all positions
#             return Position.objects.all().order_by("-timestamp")

#         # Other users cannot access any positions
#         raise PermissionDenied("You do not have permission to view this resource.")