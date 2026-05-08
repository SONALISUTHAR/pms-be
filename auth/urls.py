from django.urls import path
from .views import CustomTokenRefreshView, CustomTokenObtainPairView, EmployeeEmailLoginView
from api.ForgetPassword.view import PasswordResetConfirmView

urlpatterns = [
    # existing password login
    path('token/',         CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', CustomTokenRefreshView.as_view(),    name='token_refresh'),
    path('pass-reset/<str:temp_token>/', PasswordResetConfirmView.as_view(), name='pass-reset'),

    # employee email-only login
    path('employee-login/', EmployeeEmailLoginView.as_view(), name='employee_email_login'),
]
