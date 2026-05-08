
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
# from api.Position import view as positionView
from api.Role import view as roleView
from api.Team import view as teamView
from api.Permission import view as permissionView
from api.ActivityLog import view as activityLogView
from api.TaskDependency import view as taskDependencyView
from .views import get_project_data, get_task_data, get_employee_by_project_id, teamMembers, UserPermissionsView, CheckUserType, GetUserRolesView, checkSuperuser
from api.ProgressRateOfProject.view import project_completion_percentage, task_progress_percentage, team_progress_percentage
from api.ChangeMyPassword.view import ChangeMyPasswordView
from api.ForgetPassword.view import PasswordResetRequestView

from rest_framework import routers
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

router=routers.DefaultRouter()
router.register(r'user',userView.UserViewset, basename='user'),
router.register(r'role',roleView.RoleViewset, basename='role'),
router.register(r'address',addressView.AddressViewset, basename='address'),
router.register(r'company',companyView.CompanyViewset, basename='company'),
# router.register(r'position',positionView.PositionViewset, basename='position'),
router.register(r'employee',employeeView.EmployeeViewset, basename='employee'),
router.register(r'status',statusView.StatusViewset, basename='status'),
router.register(r'project',projectView.ProjectViewset, basename='project'),
router.register(r'team',teamView.TeamViewset, basename='team'),
router.register(r'task',tasksView.TasksViewset, basename='task'),
router.register(r'subtask',subtasksView.SubtasksViewset, basename='subtask'),
router.register(r'comment',commentView.CommentViewset, basename='comment'),
router.register(r'permission', permissionView.PermissionViewset, basename='permission')
router.register(r'activitylog', activityLogView.ActivityLogViewset, basename='activitylog')
router.register(r'taskdependency', taskDependencyView.TaskDependencyViewset, basename='taskdependency'),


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
    path('userPermissionList/', UserPermissionsView.as_view(), name='userPermissionList'),
    path('checkSuperuser/', checkSuperuser.as_view(), name='checkSuperuser'),
    path('changeMyPassword/', ChangeMyPasswordView.as_view(), name='changeMyPassword'),
    path('passwordReset/', PasswordResetRequestView.as_view(), name='passwordResetRequest'),
    # path('pass-reset/<str:temp_token>/', PasswordResetConfirmView.as_view(), name='pass-reset'),  # put it in security(auth) app's urls
    path('getUserRoles/', GetUserRolesView.as_view(), name = 'getUserRoles'),
    path('checkUserType/', CheckUserType.as_view(), name='user-role'),
]