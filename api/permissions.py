from rest_framework.permissions import BasePermission, DjangoModelPermissions
from django.contrib.auth.models import Group, Permission as AuthPermission
from django.urls import resolve
import re

class CustomPermission(BasePermission):
    req = None
    allowed_groups_for_custom_api = {'admin', 'sales', 'creator', 'editor', 'manager', 'leader', 'employee', 'client', 'backoffice','support', 'CompanyUser'}
    def get_next_segment_after_api_v1(self, request):
        resolved_url = resolve(request.path_info)
        url_path = resolved_url.route
        pattern = r'api/v1/(\w+)/\$'
        match = re.search(pattern, url_path)
        if match:
            extracted_word = match.group(1)
            return extracted_word
        else:
            None
    
    def has_permission(self, request, view):
        if(request.user.is_superuser):
            return True
        CustomPermission.req = request
        permission_codename = self.getCode(self.get_next_segment_after_api_v1(request))
        try:
            permissions = AuthPermission.objects.filter(codename=permission_codename)
            if not permissions.exists():
                raise AuthPermission.DoesNotExist
            permission = permissions.first()

            groups_with_permission = Group.objects.filter(permissions=permission)
            user_groups = request.user.groups.all()
            for group in user_groups:
                if group in groups_with_permission:
                    return DjangoModelPermissions().has_permission(request, view)
            return False
        except AuthPermission.DoesNotExist:
            if(request.user.is_superuser):
                return True
            if request.user and request.user.is_authenticated:
                user_groups = set(request.user.groups.values_list('name', flat=True))
                return bool(user_groups & self.allowed_groups_for_custom_api)
            # return False
 
    def getCode(self,codeFor):
        try:
            if CustomPermission.req.method == 'POST':
                return 'add_'+codeFor
            elif CustomPermission.req.method == 'GET':
                return 'view_'+codeFor
            elif CustomPermission.req.method == 'DELETE':
                return 'delete_'+codeFor
            elif CustomPermission.req.method == 'PUT':
                return 'change_'+codeFor
            else:
                return False
        except:
            return True
        




















# class IsCompanyUserOrReadOnly(BasePermission):
#     """
#     Allows access only to CompanyUser group for their own company's records.
#     Superusers have full access.
#     """
#     def has_permission(self, request, view):
#         if request.user.is_superuser:
#             return True
#         return request.user.groups.filter(name='CompanyUser').exists()

#     def has_object_permission(self, request, view, obj):
#         if request.user.is_superuser:
#             return True
#         return obj.company == request.user.employee.company


# class IsProjectManagerOrReadOnly(BasePermission):
#     """
#     Allows access only to ProjectManager group for their own projects.
#     Superusers have full access.
#     """
#     def has_permission(self, request, view):
#         if request.user.is_superuser:
#             return True
#         return request.user.groups.filter(name='ProjectManager').exists()

#     def has_object_permission(self, request, view, obj):
#         if request.user.is_superuser:
#             return True
#         return obj.manager == request.user.employee


# class IsTeamLeaderOrReadOnly(BasePermission):
#     """
#     Allows access only to TeamLeader group for their own team's tasks.
#     Superusers have full access.
#     """
#     def has_permission(self, request, view):
#         if request.user.is_superuser:
#             return True
#         return request.user.groups.filter(name='TeamLeader').exists()

#     def has_object_permission(self, request, view, obj):
#         if request.user.is_superuser:
#             return True
#         return obj.team.leader == request.user.employee
