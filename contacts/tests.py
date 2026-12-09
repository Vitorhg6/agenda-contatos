from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Contact

User = get_user_model()


class ContactCrudTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user('ana@example.com', 'senha-de-teste-123')
        cls.contact = Contact.objects.create(owner=cls.user, name='Carlos')

    def setUp(self):
        self.client.force_login(self.user)

    def test_create_contact_for_logged_user(self):
        response = self.client.post(
            reverse('contact_create'),
            {'name': 'Bruna', 'phone': '11 90000-0000'},
            follow=True,
        )

        self.assertRedirects(response, reverse('home'))
        self.assertContains(response, 'Contato cadastrado com sucesso.')
        contact = Contact.objects.get(name='Bruna')
        self.assertEqual(contact.owner, self.user)
        self.assertEqual(contact.phone, '11 90000-0000')

    def test_create_contact_without_name_is_rejected(self):
        response = self.client.post(reverse('contact_create'), {'name': ''})

        self.assertEqual(response.status_code, 200)
        self.assertIn('name', response.context['form'].errors)
        self.assertEqual(Contact.objects.count(), 1)

    def test_list_contacts_ordered_by_name_ignoring_case(self):
        Contact.objects.create(owner=self.user, name='bruna')
        Contact.objects.create(owner=self.user, name='Amanda')

        response = self.client.get(reverse('home'))

        names = [contact.name for contact in response.context['contacts']]
        self.assertEqual(names, ['Amanda', 'bruna', 'Carlos'])

    def test_edit_contact(self):
        response = self.client.post(
            reverse('contact_update', args=[self.contact.pk]),
            {'name': 'Carlos Silva', 'email': 'carlos@example.com'},
            follow=True,
        )

        self.assertRedirects(response, reverse('home'))
        self.assertContains(response, 'Contato atualizado com sucesso.')
        self.contact.refresh_from_db()
        self.assertEqual(self.contact.name, 'Carlos Silva')
        self.assertEqual(self.contact.email, 'carlos@example.com')

    def test_delete_confirmation_does_not_delete(self):
        response = self.client.get(reverse('contact_delete', args=[self.contact.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Contact.objects.filter(pk=self.contact.pk).exists())

    def test_delete_contact_via_post(self):
        response = self.client.post(
            reverse('contact_delete', args=[self.contact.pk]), follow=True
        )

        self.assertRedirects(response, reverse('home'))
        self.assertContains(response, 'Contato excluído com sucesso.')
        self.assertFalse(Contact.objects.filter(pk=self.contact.pk).exists())


class ContactSearchTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user('ana@example.com', 'senha-de-teste-123')
        Contact.objects.create(
            owner=cls.user, name='Bruna', phone='1111-1111', email='bruna@alfa.com'
        )
        Contact.objects.create(
            owner=cls.user, name='Carlos', phone='2222-2222', email='carlos@beta.com'
        )

    def setUp(self):
        self.client.force_login(self.user)

    def search(self, term):
        response = self.client.get(reverse('home'), {'q': term})
        return [contact.name for contact in response.context['contacts']]

    def test_search_by_name_ignoring_case(self):
        self.assertEqual(self.search('BRU'), ['Bruna'])

    def test_search_by_phone(self):
        self.assertEqual(self.search('2222'), ['Carlos'])

    def test_search_by_email(self):
        self.assertEqual(self.search('alfa.com'), ['Bruna'])

    def test_search_without_results(self):
        self.assertEqual(self.search('inexistente'), [])
