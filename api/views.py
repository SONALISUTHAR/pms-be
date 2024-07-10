from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from api.Project.model import Project
from api.Tasks.model import Task
from api.Subtasks.model import Subtask
from api.Project.serializer import ProjectSerializer
from api.Tasks.serializer import TasksSerializer
from api.Subtasks.serializer import SubtasksSerializer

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
                'assignee':task.assignee.name,
                'team': task.team,
                'priority': task.priority,
                'due_Date': task.due_Date,
                'comment': task.comment,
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