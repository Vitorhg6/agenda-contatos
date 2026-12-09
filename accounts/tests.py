from django.contrib.auth import SESSION_KEY, get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AuthenticationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user('ana@example.com', 'senha-de-teste-123')

    def login(self, password='senha-de-teste-123'):
        # O LoginView do Django usa o campo "username" também para o e-mail.
        return self.client.post(
            reverse('login'),
            {'username': 'ana@example.com', 'password': password},
        )

    def test_protected_pages_redirect_anonymous_user_to_login(self):
        urls = [
            reverse('home'),
            reverse('contact_create'),
            reverse('contact_update', args=[1]),
            reverse('contact_delete', args=[1]),
        ]
        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertRedirects(response, f"{reverse('login')}?next={url}")

    def test_login_with_email_and_password(self):
        response = self.login()

        self.assertRedirects(response, reverse('home'))
        self.assertEqual(self.client.session[SESSION_KEY], str(self.user.pk))

    def test_login_with_wrong_password_fails(self):
        response = self.login(password='errada')

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].non_field_errors())
        self.assertNotIn(SESSION_KEY, self.client.session)

    def test_logout_via_post(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse('logout'))

        self.assertRedirects(response, reverse('login'))
        self.assertNotIn(SESSION_KEY, self.client.session)

    def test_logout_via_get_is_not_allowed(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('logout'))

        self.assertEqual(response.status_code, 405)
        self.assertIn(SESSION_KEY, self.client.session)
