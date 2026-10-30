from django.test import TestCase
from rest_framework.test import APIClient
from myapp.models import User


class UserRegistrationTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_registration_saves_phone(self):
        response = self.client.post(
            '/api/userregister/',
            {
                'username': 'New User',
                'email': 'new@example.com',
                'password': 'StrongPass123!',
                'phone': '1234567890',
            },
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(phone='1234567890').exists())

    def test_duplicate_phone_returns_validation_error(self):
        User.objects.create_user(
            username='existing@example.com',
            email='existing@example.com',
            password='StrongPass123!',
            full_name='Existing User',
            phone='1234567890',
        )

        response = self.client.post(
            '/api/userregister/',
            {
                'username': 'New User',
                'email': 'new@example.com',
                'password': 'StrongPass123!',
                'phone': '1234567890',
            },
            format='json',
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('phone', response.data)
