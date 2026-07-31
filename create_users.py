from django.contrib.auth import get_user_model
from profiles.models import Profile

User = get_user_model()

# Create test users
users_data = [
    {'username': 'testuser', 'email': 'test@example.com', 'password': 'TestPass123'},
    {'username': 'alice', 'email': 'alice@example.com', 'password': 'AlicePass123'},
    {'username': 'bob', 'email': 'bob@example.com', 'password': 'BobPass123'},
]

for user_data in users_data:
    user, created = User.objects.get_or_create(username=user_data['username'])
    if created:
        user.email = user_data['email']
        user.set_password(user_data['password'])
        user.save()
        Profile.objects.get_or_create(user=user)
        print(f"✓ Created user: {user_data['username']} | Password: {user_data['password']}")
    else:
        print(f"✓ User already exists: {user_data['username']}")
