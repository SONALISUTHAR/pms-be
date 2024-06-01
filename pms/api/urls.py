"""
URL configuration for pms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from api.company import views as companyView
from api.Employee import view as EmployeeView
from api.project import view as projectView
from api.status import view as statusView
from api.tasks import view as tasksView
from api.comment import view as commentView
# from api.member import view as memberView
from api.address import view as addressView 
from api.subtasks import view as subtasksView
from rest_framework import routers
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

router=routers.DefaultRouter()
router.register(r'companies',companyView.CompanyViewset),
router.register(r'Employee',EmployeeView.EmployeeViewset),
router.register(r'project',projectView.projectViewset),
router.register(r'tasks',tasksView.tasksViewset),
router.register(r'status',statusView.statusViewset),
router.register(r'comment',commentView.commentViewset),
# router.register(r'member',memberView.memberViewset),
router.register(r'address',addressView.addressViewset),
router.register(r'subtasks',subtasksView.subtasksViewset),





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

]