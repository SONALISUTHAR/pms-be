from rest_framework.permissions import BasePermission, DjangoModelPermissions
from django.contrib.auth.models import Group, Permission as AuthPermission
from django.urls import resolve
import re

class CustomPermission(BasePermission):
    req = None

    def get_next_segment_after_api_v1(self, request):
        resolved_url = resolve(request.path_info)
        url_path = resolved_url.route
        # pattern = r'api/v1/(\w+)/\$'  # fixed pattern to capture the word after api/v1/
        # Update the pattern to correctly capture the segment after api/v1/
        pattern = r'^api/v1/(\w+)/'
        match = re.search(pattern, url_path)
        if match:
            extracted_word = match.group(1)
            return extracted_word
        else:
            return None  # Return None if no match is found

    def has_permission(self, request, view):
        # Grant all permissions to superusers
        if request.user.is_superuser:
            return True

        CustomPermission.req = request
        checkPermissionFor = self.get_next_segment_after_api_v1(request)
        
        if checkPermissionFor is None:
            return False  # Return False if the model cannot be determined

        permission_codename = self.getCode(checkPermissionFor)
        if not permission_codename:
            return False  # Return False if permission_codename is not valid

        # print(f"Generated permission_codename: {permission_codename}")

        try:
            permission = AuthPermission.objects.get(codename=permission_codename)
            # print(f"Found permission: {permission}")

            groups_with_permission = Group.objects.filter(permissions=permission)
            # print(f"Groups with permission: {groups_with_permission}")

            user_groups = request.user.groups.all()
            for group in user_groups:
                if group in groups_with_permission:
                    return DjangoModelPermissions().has_permission(request, view)

            return False
        except AuthPermission.DoesNotExist:
            #print(f"Permission with codename '{permission_codename}' does not exist.")
            return False

    def getCode(self, codeFor):
        method = CustomPermission.req.method
        if method == 'POST':
            return 'add_' + codeFor
        elif method == 'GET':
            return 'view_' + codeFor
        elif method == 'DELETE':
            return 'delete_' + codeFor
        elif method == 'PUT':
            return 'change_' + codeFor
        else:
            return None  # Return None for invalid methods
