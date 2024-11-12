from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from api.Project.model import Project
from api.Tasks.model import Task
from api.Subtasks.model import Subtask
from api.Team.model import Team
from api.Project.serializer import ProjectSerializer
from api.Tasks.serializer import TasksSerializer
from api.Subtasks.serializer import SubtasksSerializer
from api.Employee.serializer import EmployeeSerializer
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from api.Permission.serializer import PermissionSerializer
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse


@api_view(['GET'])
def get_project_data(request, project_id):
    try:
        # Fetch the project
        project = Project.objects.get(id=project_id)
        project_data = {
            'id': project.id,
            'title': project.title,
            'manager':project.manager.name,
            'description': project.description,
            'status_title': project.status.title if project.status else None,
            'priority': project.priority,
            'due_Date': project.due_Date,
            'company_name': project.company.name,
        }

        # Fetch tasks related to the project
        tasks = Task.objects.filter(project=project)
        task_data = []
        for task in tasks:
            task_dict = {
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'tags': task.tags,
                'status_title': task.status.title if task.status else None,
                'assignee_name':task.assignee.name,
                'team_title': task.team.title,
                'priority': task.priority,
                'due_Date': task.due_Date,
                'comment': task.comment,
                'owner': task.owner.first_name,
            }
            task_data.append(task_dict)

        # Fetch subtasks related to each task
        subtask_data = {}
        for task in tasks:
            subtasks = Subtask.objects.filter(tasks=task)
            subtasks_list = []
            for subtask in subtasks:
                subtask_dict = {
                    'id': subtask.id,
                    'title': subtask.title,
                    'description': subtask.description,
                    'status_title': subtask.status.title if subtask.status else None,
                    'task_title': subtask.tasks.title,
                    'assignee_name':subtask.assignee.name,
                    'owner_name':subtask.owner.first_name,
                    'project_title':subtask.project.title

                }
                subtasks_list.append(subtask_dict)
            subtask_data[str(task.id)] = subtasks_list

        # Combine the data
        response_data = {
            'project': project_data,
            'tasks': task_data,
            'subtasks': subtask_data
        }

        return Response(response_data, status=status.HTTP_200_OK)
    except Project.DoesNotExist:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)
    

@api_view(['GET'])
def get_task_data(request, task_id):
    try:
        # Fetch the task
        task = Task.objects.get(id=task_id)
        task_data = {
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'tags': task.tags,
            'status_title': task.status.title if task.status else None,
            'assignee_name': task.assignee.name if task.assignee else None,
            'team_title': task.team.title if task.team else None,
            'priority': task.priority,
            'due_Date': task.due_Date,
            'comment': task.comment,
            'project_title': task.project.title,
            'owner_name': task.owner.first_name,
            'created_by_employee': task.created_by.first_name,
            'updated_by_employee': task.updated_by.first_name,
        }

        # Fetch subtasks related to the specific task
        sub_tasks = Subtask.objects.filter(tasks=task)
        sub_task_data = []
        for subtask in sub_tasks:
            subtask_dict = {
                'id': subtask.id,
                'title': subtask.title,
                'description': subtask.description,
                'status_title': subtask.status.title if subtask.status else None,
                'task_title': subtask.tasks.title if subtask.tasks else None,
                'assignee_name': subtask.assignee.name if subtask.assignee else None,
                'owner_name': subtask.owner.first_name if subtask.owner else None,
                'project_title': subtask.project.title if subtask.project else None,
                'created_by_employee': subtask.created_by.first_name if subtask.created_by else None,
                'updated_by_employee': subtask.updated_by.first_name if subtask.updated_by else None,
            }
            sub_task_data.append(subtask_dict)

        # Combine the data
        response_data = {
            'task': task_data,
            'subtasks': sub_task_data
        }

        return Response(response_data, status=status.HTTP_200_OK)
    except Task.DoesNotExist:
        return Response({'error': 'task not found'}, status=status.HTTP_404_NOT_FOUND)
    


@api_view(['GET'])
def get_employee_by_project_id(request, project_id):
    try:
        # Fetch the project
        project = Project.objects.get(id=project_id)
        
        # Fetch teams associated with the project
        teams = Team.objects.filter(project=project)
        
        # Collect employees from these teams
        employee_set = set()
        for team in teams:
            for employee in team.employees.all():
                employee_set.add(employee)
        
        # Serialize the employee data
        employee_data = [{
            'id': employee.id,
            'name': employee.name,
            'email': employee.email,
            'address': employee.address.id,
            'phone': employee.phone,
            'about': employee.about,
            # 'position': employee.position.id,
            'company': employee.company.id,
            'created_at': employee.created_at,
            'updated_at': employee.updated_at
        } for employee in employee_set]

        return Response({'employees': employee_data}, status=status.HTTP_200_OK)
    
    except Project.DoesNotExist:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)
    

@api_view(['GET'])
def teamMembers(request, team_id):
    try:
        team = Team.objects.get(pk=team_id)
        employees = team.employees.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)
    except Team.DoesNotExist:
        return Response(status=404)

class checkSuperuser(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        user_type = 'regular'

        # Check if the user is a superuser
        if user.is_superuser:
            user_type = 'superuser'
        else:
            # Get the user's groups
            groups = user.groups.values_list('name', flat=True)

            # Check for specific groups
            if 'backoffice' in groups:
                user_type = 'backoffice'
            elif 'projectManager' in groups:
                user_type = 'projectManager'
            elif 'teamLeader' in groups:
                user_type = 'teamLeader'
            elif 'employee' in groups:
                user_type = 'employee'

        return Response({'user_type': user_type})

class UserPermissionsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user
        group_permissions = []

        # Get all groups the user is part of
        groups = user.groups.all()

        # Collect permissions for each group
        for group in groups:
            permissions = group.permissions.all()
            group_permissions.append({
                'group_name': group.name,
                'permissions': PermissionSerializer(permissions, many=True).data
            })

        return Response(group_permissions)
    

class GetUserRolesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        
        if user.is_superuser:
            # Superuser's roles include 'superuser' plus any other groups they belong to
            roles = list(user.groups.values_list('name', flat=True)) + ["superuser"]
        else:
            # For other users, return the groups they belong to
            roles = user.groups.values_list('name', flat=True)
        
        return Response({"roles": list(roles)}, status=status.HTTP_200_OK)
    


class CheckUserType(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, *args, **kwargs):
        user = request.user
        user_groups = user.groups.all()
        role_names = [group.name for group in user_groups]
        # Add "superuser" if the user is a superuser
        if user.is_superuser:
            role_names.append("superuser")
        if not role_names:
            role_names = ["No Role Assigned"]

        return Response({"roles": role_names})