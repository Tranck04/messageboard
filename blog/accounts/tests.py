from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AccountsTests(TestCase):
    def test_signup_page_status_code(self):
        response = self.client.get("/accounts/signup/")
        self.assertEqual(response.status_code, 200)

    def test_signup_url_name(self):
        response = self.client.get(reverse("signup"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sign Up")
        self.assertTemplateUsed(response, "registration/signup.html")

    def test_signup_form_creates_user(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "newuser",
                "password1": "A-very-strong-password-2026",
                "password2": "A-very-strong-password-2026",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(get_user_model().objects.filter(username="newuser").exists())

    def test_login_page_status_code(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Log In")
        self.assertTemplateUsed(response, "registration/login.html")

    def test_login_and_logout(self):
        get_user_model().objects.create_user(
            username="testuser",
            email="test@email.com",
            password="secret-password-2026",
        )
        login_response = self.client.post(
            reverse("login"),
            {
                "username": "testuser",
                "password": "secret-password-2026",
            },
        )
        self.assertEqual(login_response.status_code, 302)

        logout_response = self.client.post(reverse("logout"))
        self.assertEqual(logout_response.status_code, 302)
