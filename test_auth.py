from django.contrib.auth.models import User
from django.contrib.auth import authenticate

# Check if user exists
try:
    user = User.objects.get(email='admin@gmail.com')
    print(f"User found: {user.username}")
    print(f"Email: {user.email}")
    print(f"Is active: {user.is_active}")
    print(f"Is staff: {user.is_staff}")
    print(f"Is superuser: {user.is_superuser}")
    
    # Test authentication
    auth_user = authenticate(email='admin@gmail.com', password='Welcome@1')
    if auth_user:
        print("Authentication successful!")
    else:
        print("Authentication failed - password incorrect")
except User.DoesNotExist:
    print("User with email 'admin@gmail.com' does not exist")
    print("\nCreating user...")
    user = User.objects.create_user(
        username='admin',
        email='admin@gmail.com',
        password='Welcome@1',
        is_staff=True,
        is_superuser=True
    )
    print(f"User created: {user.username}")
