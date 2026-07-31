from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from profiles.models import Profile


class RegistrationTests(TestCase):
    def test_registration_creates_profile_and_logs_user_in(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'tester',
                'email': 'tester@example.com',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            },
        )

        self.assertEqual(response.status_code, 302)
        user = get_user_model().objects.get(username='tester')
        self.assertTrue(Profile.objects.filter(user=user).exists())
        self.assertTrue(user.is_authenticated)
