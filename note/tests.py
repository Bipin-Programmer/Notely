from django.test import TestCase
from django.urls import reverse


class RegisterTests(TestCase):
    def test_registration_logs_user_in(self):
        response = self.client.post(
            reverse('note:register'),
            {
                'username': 'newuser',
                'email': 'newuser@example.com',
                'password1': 'S0me-long-Unique-Password!42',
                'password2': 'S0me-long-Unique-Password!42',
            },
        )

        self.assertRedirects(response, reverse('note:home'))
        self.assertContains(
            self.client.get(reverse('note:home')),
            'Welcome back, newuser.',
        )
