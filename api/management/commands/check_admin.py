from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

class Command(BaseCommand):
    help = 'Check or create admin user'

    def handle(self, *args, **kwargs):
        email = 'admin@gmail.com'
        password = 'Welcome@1'
        
        try:
            user = User.objects.get(email=email)
            self.stdout.write(f"User found: {user.username}")
            self.stdout.write(f"Email: {user.email}")
            self.stdout.write(f"Is active: {user.is_active}")
            
            # Test authentication
            auth_user = authenticate(email=email, password=password)
            if auth_user:
                self.stdout.write(self.style.SUCCESS("✓ Authentication successful!"))
            else:
                self.stdout.write(self.style.ERROR("✗ Authentication failed - password incorrect"))
                self.stdout.write("Resetting password...")
                user.set_password(password)
                user.save()
                self.stdout.write(self.style.SUCCESS("✓ Password reset successfully"))
        except User.DoesNotExist:
            self.stdout.write(self.style.WARNING(f"User with email '{email}' does not exist"))
            self.stdout.write("Creating user...")
            user = User.objects.create_user(
                username='admin',
                email=email,
                password=password,
                is_staff=True,
                is_superuser=True,
                is_active=True
            )
            self.stdout.write(self.style.SUCCESS(f"✓ User created: {user.username}"))
