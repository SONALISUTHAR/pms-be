import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pms.settings.local')
django.setup()

from django.contrib.auth.models import User

email = 'admin@gmail.com'
username = 'admin'
password = 'Welcome@1'

try:
    user = User.objects.get(username=username)
    print(f"User found: {user.username}, email: {user.email}")
    user.email = email
    user.set_password(password)
    user.is_active = True
    user.is_superuser = True
    user.is_staff = True
    user.save()
    print("Email and password updated successfully")
except User.DoesNotExist:
    print(f"Creating superuser with email: {email}")
    user = User.objects.create_superuser(
        username=username,
        email=email,
        password=password
    )
    print(f"Superuser created: {user.username}")

print(f"\nLogin credentials:")
print(f"Email: {email}")
print(f"Password: {password}")
