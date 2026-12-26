from django.contrib import admin
from django.contrib.auth.models import User
from rest_framework.test import APITestCase


class AuthenticationTests(APITestCase):
    def setUp(self):
        self.registration = {"username": "alex", "email": "alex@example.com", "password": "12345678"}

    def register(self, **changes):
        return self.client.post('/api/register/', {**self.registration, **changes}, format='json')

    def login(self, username='alex', password='12345678'):
        return self.client.post('/api/login/', {'username': username, 'password': password}, format='json')

    def authenticate_user(self):
        self.register()
        response = self.login()
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + response.data['access'])
        return response.data

    def test_register_hashes_password_and_does_not_return_it(self):
        response = self.register()
        self.assertEqual(response.status_code, 201)
        self.assertNotIn('password', response.data)
        user = User.objects.get(username='alex')
        self.assertNotEqual(user.password, self.registration['password'])
        self.assertTrue(user.check_password(self.registration['password']))

    def test_duplicate_and_invalid_registration(self):
        self.register()
        self.assertEqual(self.register().status_code, 400)
        self.assertEqual(self.register(username='ALEx').status_code, 400)
        self.assertEqual(self.register(username='other', email='invalid').status_code, 400)
        self.assertEqual(self.register(username='other', password='short').status_code, 400)
        self.assertEqual(User.objects.count(), 1)

    def test_login_and_wrong_credentials(self):
        self.register()
        result = self.login()
        self.assertEqual(result.status_code, 200)
        self.assertIn('access', result.data)
        self.assertIn('refresh', result.data)
        self.assertEqual(self.login(password='wrong').status_code, 401)
        self.assertEqual(self.login(username='unknown').status_code, 401)

    def test_profile_requires_valid_access_token(self):
        self.assertEqual(self.client.get('/api/profile/').status_code, 401)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer invalid')
        self.assertEqual(self.client.get('/api/profile/').status_code, 401)
        self.client.credentials()
        tokens = self.authenticate_user()
        response = self.client.get('/api/profile/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(dict(response.data), {'username': 'alex', 'email': 'alex@example.com'})
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + tokens['refresh'])
        self.assertEqual(self.client.get('/api/profile/').status_code, 401)

    def test_profile_update_and_password_revocation(self):
        tokens = self.authenticate_user()
        response = self.client.put('/api/profile/', {'username': 'alex2', 'email': 'new@example.com', 'password': 'newpassword1'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(dict(response.data), {'username': 'alex2', 'email': 'new@example.com'})
        self.assertTrue(User.objects.get(username='alex2').check_password('newpassword1'))
        self.assertEqual(self.client.get('/api/profile/').status_code, 401)
        self.client.credentials()
        self.assertEqual(self.login(username='alex2', password='newpassword1').status_code, 200)
        self.assertEqual(self.client.post('/api/token/refresh/', {'refresh': tokens['refresh']}, format='json').status_code, 401)

    def test_reject_duplicate_username_update(self):
        self.authenticate_user()
        User.objects.create_user(username='other', password='password1')
        self.assertEqual(self.client.put('/api/profile/', {'username': 'other'}, format='json').status_code, 400)
        self.assertTrue(User.objects.filter(username='alex').exists())

    def test_delete_and_old_token(self):
        self.authenticate_user()
        self.assertEqual(self.client.delete('/api/profile/').status_code, 204)
        self.assertFalse(User.objects.filter(username='alex').exists())
        self.assertEqual(self.client.get('/api/profile/').status_code, 401)

    def test_refresh(self):
        tokens = self.authenticate_user()
        self.client.credentials()
        response = self.client.post('/api/token/refresh/', {'refresh': tokens['refresh']}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('access', response.data)
        self.assertEqual(self.client.post('/api/token/refresh/', {'refresh': 'invalid'}, format='json').status_code, 401)

    def test_admin_configuration(self):
        user_admin = admin.site._registry[User]
        self.assertEqual(user_admin.list_display, ('username', 'email', 'is_active', 'date_joined'))
        self.assertEqual(user_admin.search_fields, ('username', 'email'))
        self.assertEqual(user_admin.list_filter, ('is_active',))
