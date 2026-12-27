from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from .demo import DEMO_PASSWORD, DEMO_USERNAME, reset_demo_data
from .models import Categories, Info


class CrmTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('staff', password='test-only')
        self.category = Categories.objects.create(name='VIP')
        self.client_record = Info.objects.create(
            fName='Mona', lName='Ali', tall=165, weight=60, price='150.00', addres='Cairo'
        )
        self.client_record.categories.add(self.category)

    def form_data(self, **changes):
        data = {
            'fName': 'Omar', 'lName': 'Hassan', 'tall': 180, 'weight': 80,
            'price': '200.00', 'addres': 'Giza', 'categories': [self.category.id],
        }
        return {**data, **changes}

    def test_private_pages_require_login(self):
        for url in (
            reverse('dashboard'),
            reverse('info'),
            reverse('search'),
            reverse('view_info', args=[self.client_record.id]),
            reverse('update_info', args=[self.client_record.id]),
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)
                self.assertIn(reverse('login'), response.url)

    def test_new_account_needs_admin_approval(self):
        self.client.post(reverse('register'), {
            'username': 'newuser', 'email': 'new@example.com',
            'password1': 'S0me-long-pass', 'password2': 'S0me-long-pass',
        })
        credentials = {'username': 'newuser', 'password': 'S0me-long-pass'}
        response = self.client.post(reverse('login'), credentials)
        self.assertContains(response, 'waiting for approval')
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 302)

        # An admin approves the account from the users list.
        admin = Client()
        admin.force_login(User.objects.create_superuser('boss', password='test-only'))
        admin.post(reverse('admin:auth_user_changelist'), {
            'action': 'approve_accounts',
            '_selected_action': [User.objects.get(username='newuser').id],
        })
        self.assertRedirects(self.client.post(reverse('login'), credentials), reverse('dashboard'))

    def test_status_message_is_shown_once(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('info'), self.form_data(), follow=True)
        self.assertContains(response, 'Info added successfully', count=1)

    def test_dashboard_shows_client_and_category(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('dashboard'))
        self.assertContains(response, 'Mona')
        self.assertContains(response, 'VIP')

    def test_create_and_update(self):
        self.client.force_login(self.user)
        self.client.post(reverse('info'), self.form_data())
        record = Info.objects.get(fName='Omar')
        self.client.post(reverse('update_info', args=[record.id]), self.form_data(addres='Alexandria'))
        record.refresh_from_db()
        self.assertEqual(record.addres, 'Alexandria')

    def test_search(self):
        self.client.force_login(self.user)
        self.assertContains(self.client.get(reverse('search'), {'q': 'mon'}), 'Mona')
        self.assertNotContains(self.client.get(reverse('search'), {'q': 'zzz'}), 'Mona')

    def test_delete_only_works_with_post(self):
        self.client.force_login(self.user)
        url = reverse('delete_info', args=[self.client_record.id])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertTrue(Info.objects.filter(id=self.client_record.id).exists())
        self.client.post(url)
        self.assertFalse(Info.objects.filter(id=self.client_record.id).exists())

    def test_demo_data_can_be_reset(self):
        User.objects.all().delete()
        reset_demo_data()
        reset_demo_data()
        self.assertEqual(Info.objects.count(), 6)
        self.assertTrue(self.client.login(username=DEMO_USERNAME, password=DEMO_PASSWORD))
        self.assertFalse(User.objects.get(username=DEMO_USERNAME).is_staff)

    def test_registration_is_off_in_the_demo(self):
        with self.settings(DEMO_MODE=True):
            self.assertRedirects(self.client.get(reverse('register')), reverse('login'))
