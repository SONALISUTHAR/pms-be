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
from api.ForgetPassword.view import PasswordResetConfirmView

urlpatterns = [
    path("admin/", admin.site.urls),
    path('api/v1/',include('api.urls')), #api app
    path('auth/',include('auth.urls')),
    path('api-auth/',include('rest_framework.urls',namespace='rest_framework')), # it will show login on top-right corner of api, in which user doesnot need to be staff or admin
    path('api/', include('notifications.urls')), #notification app
    path('pass-reset/<str:temp_token>/', PasswordResetConfirmView.as_view(), name='pass-reset'),
]
