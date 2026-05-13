from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.urls import reverse

class BlogAccessTest(TestCase):
    def test_homepage_requires_login(self):
        """Ensure unauthenticated users are redirected to login."""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)