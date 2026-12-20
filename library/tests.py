from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Book


class RegistrationTests(TestCase):
    def test_registration_creates_account_and_logs_user_in(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "new_reader",
                "email": "reader@example.com",
                "password1": "StrongPassword!42",
                "password2": "StrongPassword!42",
            },
        )

        self.assertRedirects(response, reverse("dashboard"))
        user = User.objects.get(username="new_reader")
        self.assertEqual(user.email, "reader@example.com")
        self.assertTrue(user.check_password("StrongPassword!42"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_registration_shows_password_mismatch_without_creating_account(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "mismatch_reader",
                "email": "reader@example.com",
                "password1": "StrongPassword!42",
                "password2": "DifferentPassword!42",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("password2", response.context["form"].errors)
        self.assertFalse(User.objects.filter(username="mismatch_reader").exists())


class SampleCatalogTests(TestCase):
    def test_sample_books_are_available(self):
        self.assertGreaterEqual(Book.objects.count(), 8)
        self.assertTrue(Book.objects.filter(title="1984").exists())
