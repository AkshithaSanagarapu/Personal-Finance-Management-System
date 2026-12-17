from django.test import TestCase, SimpleTestCase
from django.contrib.auth.models import User
from .classification import categorize
from .forecasting import forecast, daily_forecast_data


class PredictionTests(SimpleTestCase):
    def test_known_description(self):
        self.assertEqual(categorize('Uber taxi'), 'Transport')

    def test_unknown_description(self):
        self.assertEqual(categorize('xyzzy'), 'Other')

    def test_empty_history(self):
        self.assertIsNone(forecast([])['amount'])
        self.assertEqual(daily_forecast_data([])['days'], [])

    def test_daily_fallback(self):
        result = daily_forecast_data([{'date': '2025-01-01', 'amount': 10, 'category': 'Food'}])
        self.assertEqual(len(result['days']), 30)
        self.assertEqual(result['categories']['Food'], 300)
        self.assertEqual(result['days'][0]['date'], '2025-01-02')


class TransactionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='demo', password='test-password')
        self.client.force_login(self.user)
        self.data = {'kind': 'expense', 'description': 'Uber taxi', 'amount': '12.50', 'date': '2025-01-01'}

    def test_crud_and_isolation(self):
        response = self.client.post('/api/transactions/', self.data, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        pk = response.json()['id']
        self.assertEqual(self.client.get('/api/transactions/').json()[0]['category'], 'Transport')
        self.data['amount'] = '15.00'
        self.assertEqual(self.client.put(f'/api/transactions/{pk}/', self.data, content_type='application/json').status_code, 200)
        other = User.objects.create_user(username='other')
        self.client.force_login(other)
        self.assertEqual(self.client.get('/api/transactions/').json(), [])
        self.assertEqual(self.client.delete(f'/api/transactions/{pk}/').status_code, 404)
        self.client.force_login(self.user)
        self.assertEqual(self.client.delete(f'/api/transactions/{pk}/').status_code, 200)
        self.assertEqual(self.client.get('/api/transactions/').json(), [])

    def test_authentication_required(self):
        self.client.logout()
        self.assertEqual(self.client.get('/api/transactions/').status_code, 401)

    def test_invalid_amount(self):
        self.data['amount'] = '-1'
        self.assertEqual(self.client.post('/api/transactions/', self.data, content_type='application/json').status_code, 400)
