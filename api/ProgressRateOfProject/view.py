# views.py
from django.db.models import Count, Q
from django.http import JsonResponse
from api.Project.model import Project
from api.Tasks.model import Task
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404



#project progress report
def project_completion_percentage(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    
    # Get all tasks for the project
    total_tasks = project.fk_tasks_project.count()
    
    # Filter tasks based on different status titles
    completed_tasks = project.fk_tasks_project.filter(status__title__in=['Done', 'Completed', 'Ready']).count()
    in_progress_tasks = project.fk_tasks_project.filter(status__title__in=['TODO', 'InProgress', 'Block']).count()
    
    # Calculate percentages
    completion_percentage = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    in_progress_percentage = (in_progress_tasks / total_tasks) * 100 if total_tasks > 0 else 0
    
    return JsonResponse({
        'project_id': project_id,
        'completion_percentage': completion_percentage,
        'in_progress_percentage': in_progress_percentage,
    })

class ProjectCompletionView(APIView):
    def get(self, request, project_id):
        project = get_object_or_404(Project, id=project_id)
        
        # Get all tasks for the project
        total_tasks = project.fk_tasks_project.count()
        
        # Filter tasks based on different status titles
        completed_tasks = project.fk_tasks_project.filter(status__title__in=['Done', 'Completed', 'Ready']).count()
        in_progress_tasks = project.fk_tasks_project.filter(status__title__in=['TODO', 'InProgress', 'Block']).count()
        
        # Calculate percentages
        completion_percentage = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
        in_progress_percentage = (in_progress_tasks / total_tasks) * 100 if total_tasks > 0 else 0
        
        return Response({
            'project_id': project_id,
            'completion_percentage': completion_percentage,
            'in_progress_percentage': in_progress_percentage,
        }, status=status.HTTP_200_OK)
    


#task progress report
def task_progress_percentage(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    # Get all subtasks for the task using the related_name 'subtask_task_FK'
    total_subtasks = task.subtask_task_FK.count()
    
    # Filter subtasks based on different status titles
    completed_subtasks = task.subtask_task_FK.filter(status__title__in=['Done', 'Completed', 'Ready']).count()
    in_progress_subtasks = task.subtask_task_FK.filter(status__title__in=['TODO', 'InProgress', 'Block']).count()
    
    # Calculate percentages
    completion_percentage = (completed_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
    in_progress_percentage = (in_progress_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
    
    return JsonResponse({
        'task_id': task_id,
        'completion_percentage': completion_percentage,
        'in_progress_percentage': in_progress_percentage,
    })

class TaskProgressView(APIView):
    def get(self, request, task_id):
        task = get_object_or_404(Task, id=task_id)
        
        # Get all subtasks for the task using the related_name 'subtask_task_FK'
        total_subtasks = task.subtask_task_FK.count()
        
        # Filter subtasks based on different status titles
        completed_subtasks = task.subtask_task_FK.filter(status__title__in=['Done', 'Completed', 'Ready']).count()
        in_progress_subtasks = task.subtask_task_FK.filter(status__title__in=['TODO', 'InProgress', 'Block']).count()
        
        # Calculate percentages
        completion_percentage = (completed_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
        in_progress_percentage = (in_progress_subtasks / total_subtasks) * 100 if total_subtasks > 0 else 0
        
        return Response({
            'task_id': task_id,
            'completion_percentage': completion_percentage,
            'in_progress_percentage': in_progress_percentage,
        }, status=status.HTTP_200_OK)