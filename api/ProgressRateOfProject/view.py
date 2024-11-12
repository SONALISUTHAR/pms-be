from django.db.models import Count, Q
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from api.Project.model import Project
from api.Tasks.model import Task
from api.Team.model import Team
from api.permissions import CustomPermission

@api_view(['GET'])
@permission_classes([CustomPermission])
def project_completion_percentage(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    
    # Get all tasks for the project
    total_tasks = project.fk_tasks_project.count()
    
    # Filter tasks based on different status titles
    completed_tasks = project.fk_tasks_project.filter(Q(status__title__iexact='Done') | Q(status__title__iexact='Completed') | Q(status__title__iexact='Ready')).count()
    in_progress_tasks = project.fk_tasks_project.filter(status__title__iexact='InProgress').count()
    blocked_tasks = project.fk_tasks_project.filter(status__title__iexact='Block').count()
    todo_tasks = project.fk_tasks_project.filter(status__title__iexact='TODO').count()
    on_hold = project.fk_tasks_project.filter(status__title__iexact='onHold').count()
    
    # Calculate percentages
    completion_percentage = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    in_progress_percentage = (in_progress_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    block_percentage = (blocked_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    todo_percentage = (todo_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    on_hold_percentage = (on_hold / total_tasks) * 100 if total_tasks > 0 else 0
    
    response_data = {
        'project_id': project_id,
        'completion_percentage': completion_percentage,
        'in_progress_percentage': in_progress_percentage,
        'block_percentage': block_percentage,
        'todo_percentage': todo_percentage,
        'on_hold_percentage':on_hold_percentage,
    }
    
    return Response(response_data, status=status.HTTP_200_OK)

@api_view(['GET'])
def task_progress_percentage(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    # Get all subtasks for the task using the related_name 'subtask_task_FK'
    total_subtasks = task.subtask_task_FK.count()
    
    # Filter subtasks based on different status titles
    completed_subtasks = task.subtask_task_FK.filter(Q(status__title__iexact='Done') | Q(status__title__iexact='Completed') | Q(status__title__iexact='Ready')).count()
    in_progress_subtasks = task.subtask_task_FK.filter(status__title__iexact='InProgress').count()
    blocked_subtasks = task.subtask_task_FK.filter(status__title__iexact='Block').count()
    todo_subtasks = task.subtask_task_FK.filter(status__title__iexact='TODO').count()
    on_hold = task.subtask_task_FK.filter(status__title__iexact='onHold').count()
    
    # Calculate percentages
    completion_percentage = (completed_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
    in_progress_percentage = (in_progress_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
    block_percentage = (blocked_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
    todo_percentage = (todo_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
    on_hold_percentage = (on_hold / total_subtasks) * 100 if total_subtasks > 0 else 0
    
    response_data = {
        'task_id': task_id,
        'completion_percentage': completion_percentage,
        'in_progress_percentage': in_progress_percentage,
        'block_percentage': block_percentage,
        'todo_percentage': todo_percentage,
        'on_hold_percentage':on_hold_percentage,
    }
    
    return Response(response_data, status=status.HTTP_200_OK)

@api_view(['GET'])
def team_progress_percentage(request, team_id):
    team = get_object_or_404(Team, id=team_id)
    
    # Get all tasks assigned to the team
    tasks = Task.objects.filter(team=team)
    total_tasks = tasks.count()
    
    # Filter tasks based on different status titles
    completed_tasks = tasks.filter(Q(status__title__iexact='Done') | Q(status__title__iexact='Completed') | Q(status__title__iexact='Ready')).count()
    in_progress_tasks = tasks.filter(status__title__iexact='InProgress').count()
    blocked_tasks = tasks.filter(status__title__iexact='Block').count()
    todo_tasks = tasks.filter(status__title__iexact='TODO').count()
    on_hold = tasks.filter(status__title__iexact='onHold').count()
    
    # Calculate percentages
    completion_percentage = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    in_progress_percentage = (in_progress_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    block_percentage = (blocked_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    todo_percentage = (todo_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    on_hold_percentage = (on_hold / total_tasks) * 100 if total_tasks > 0 else 0
    
    response_data = {
        'team_id': team_id,
        'completion_percentage': completion_percentage,
        'in_progress_percentage': in_progress_percentage,
        'block_percentage': block_percentage,
        'todo_percentage': todo_percentage,
        'on_hold_percentage':on_hold_percentage,
    }
    
    return Response(response_data, status=status.HTTP_200_OK)
