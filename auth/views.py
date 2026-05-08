from rest_framework_simplejwt.views import TokenRefreshView, TokenObtainPairView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import (
    CustomTokenRefreshSerializer,
    CustomTokenObtainPairSerializer,
)
from api.Employee.model import Employee


# ── Existing password login (unchanged) ─────────────────────────────────────
class CustomTokenRefreshView(TokenRefreshView):
    serializer_class = CustomTokenRefreshSerializer

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


# ── Employee email-only login ────────────────────────────────────────────────
class EmployeeEmailLoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email', '').strip()
        if not email:
            return Response({'detail': 'Email is required.'}, status=status.HTTP_400_BAD_REQUEST)

        # must be a registered employee
        employee = Employee.objects.filter(email=email).first()
        if not employee or not employee.user:
            return Response({'detail': 'No employee found with this email.'}, status=status.HTTP_404_NOT_FOUND)

        user = employee.user

        # must belong to employee group only — not superuser / backoffice / manager
        if user.is_superuser:
            return Response({'detail': 'Use password login.'}, status=status.HTTP_403_FORBIDDEN)

        groups = list(user.groups.values_list('name', flat=True))
        if 'employee' not in groups:
            return Response({'detail': 'Use password login.'}, status=status.HTTP_403_FORBIDDEN)

        refresh = RefreshToken.for_user(user)
        refresh['username'] = user.username
        refresh['email']    = user.email

        return Response({
            'refresh': str(refresh),
            'access':  str(refresh.access_token),
        })
