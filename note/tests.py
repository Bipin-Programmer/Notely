from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from .models import Note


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


class NoteDetailTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username='owner', password='Password-12345!')
        self.note = Note.objects.create(
            user=self.owner,
            title='A private note',
            content='Remember this detail.',
        )
        self.client.login(username='owner', password='Password-12345!')

    def test_owner_can_view_note(self):
        response = self.client.get(
            reverse('note:note_detail', kwargs={'note_id': self.note.id})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'A private note')
        self.assertContains(response, 'Remember this detail.')

    def test_user_cannot_view_another_users_note(self):
        other_user = User.objects.create_user(username='other', password='Password-12345!')
        other_note = Note.objects.create(
            user=other_user,
            title='Not yours',
            content='Private',
        )

        response = self.client.get(
            reverse('note:note_detail', kwargs={'note_id': other_note.id})
        )

        self.assertEqual(response.status_code, 404)
