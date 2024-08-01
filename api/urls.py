
from django.contrib import admin
from django.urls import path,include
from api.Company import views as companyView
from api.Employee import view as employeeView
from api.Project import view as projectView
from api.Status import view as statusView
from api.Tasks import view as tasksView
from api.Comment import view as commentView
from api.Address import view as addressView 
from api.Subtasks import view as subtasksView
from api.User import view as userView
from api.Position import view as positionView
from api.Role import view as roleView
from api.Team import view as teamView
from api.Permission import view as permissionView
from .views import get_project_data, get_task_data, get_employee_by_project_id, teamMembers
from api.ProgressRateOfProject.view import project_completion_percentage, task_progress_percentage, team_progress_percentage

from rest_framework import routers
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

router=routers.DefaultRouter()
router.register(r'user',userView.UserViewset),
router.register(r'role',roleView.RoleViewset),
router.register(r'address',addressView.AddressViewset),
router.register(r'company',companyView.CompanyViewset),
router.register(r'position',positionView.PositionViewset),
router.register(r'employee',employeeView.EmployeeViewset),
router.register(r'status',statusView.StatusViewset),
router.register(r'project',projectView.ProjectViewset),
router.register(r'team',teamView.TeamViewset),
router.register(r'task',tasksView.TasksViewset),
router.register(r'subtask',subtasksView.SubtasksViewset),
router.register(r'comment',commentView.CommentViewset),
router.register(r'permission',permissionView.PermissionViewset),


# Create a schema view for drf-yasg
schema_view = get_schema_view(
    openapi.Info(
        title="Pms API",
        default_version='v1',
        description="Your API Description",
        terms_of_service="https://www.example.com/policies/terms/",
        contact=openapi.Contact(email="contact@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('',include(router.urls)),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('getProjectData/<uuid:project_id>/', get_project_data, name='project-task-subtask'),
    path('getTaskData/<uuid:task_id>/', get_task_data, name='task-subtask'),
    path('getEmployeeByProjectId/<uuid:project_id>/',get_employee_by_project_id, name='getEmployeeByProjectId'),
    path('projectCompletion/<uuid:project_id>/', project_completion_percentage, name='projectCompletion'),
    path('taskCompletion/<uuid:task_id>/', task_progress_percentage, name='TaskCompletion'),
    path('teamProgressPercentage/<uuid:team_id>/',team_progress_percentage, name = 'teamProgressPercentage'),
     path('teamMembers/<uuid:team_id>/', teamMembers, name='teamMembers'),
]