from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import serializers
from django.contrib.auth import authenticate


class CustomTokenRefreshSerializer(TokenRefreshSerializer):
    def validate(self, attrs):
        refresh = RefreshToken(attrs['refresh'])
        return {
            'refresh': str(refresh),
            'access':  str(refresh.access_token),
        }


class CustomTokenObtainPairSerializer(serializers.Serializer):
    email    = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, attrs):
        user = authenticate(email=attrs['email'], password=attrs['password'])
        if user is None:
            raise serializers.ValidationError('Invalid email or password')
        refresh = RefreshToken.for_user(user)
        refresh['username'] = user.username
        refresh['email']    = user.email
        return {'refresh': str(refresh), 'access': str(refresh.access_token)}
