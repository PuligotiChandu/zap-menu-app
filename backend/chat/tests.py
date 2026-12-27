import json
from datetime import datetime
from unittest.mock import patch
from rest_framework.test import APITestCase
from menu.models import MenuItem


class ChatViewTests(APITestCase):
    def setUp(self):
        self.paneer_tikka = MenuItem.objects.create(
            name='Paneer Tikka',
            description='Grilled paneer with peppers and onions.',
            price='220.00',
            category='main',
            is_veg=True,
            is_spicy=True,
        )
        MenuItem.objects.create(
            name='Paneer Lababdar',
            description='Paneer in a rich gravy.',
            price='260.00',
            category='main',
            is_veg=True,
            is_spicy=True,
        )
        MenuItem.objects.create(
            name='Chicken Biryani',
            description='Basmati rice with spiced chicken.',
            price='320.00',
            category='main',
            is_veg=False,
            is_spicy=True,
        )

    @patch.dict('os.environ', {'GEMINI_API_KEY': ''})
    def test_greeting_uses_time_of_day_without_api_key(self):
        for hour, expected_greeting in (
            (8, 'Good morning!'),
            (13, 'Good afternoon!'),
            (18, 'Good evening!'),
            (23, 'Good night!'),
        ):
            with self.subTest(hour=hour), patch(
                'chat.views.timezone.localtime',
                return_value=datetime(2026, 12, 28, hour),
            ):
                response = self.client.post('/api/chat/', {'message': 'hi'}, format='json')

            self.assertEqual(response.status_code, 200)
            self.assertTrue(response.data['answer'].startswith(expected_greeting))
            self.assertEqual(response.data['suggested_item_ids'], [])

    @patch.dict('os.environ', {'GEMINI_API_KEY': ''})
    def test_recommendation_respects_diet_category_spice_and_budget(self):
        response = self.client.post(
            '/api/chat/',
            {'message': 'suggest a spicy vegetarian main under 250'},
            format='json',
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['suggested_item_ids'], [self.paneer_tikka.id])
        self.assertIn('Paneer Tikka (₹220)', response.data['answer'])

    @patch.dict('os.environ', {'GEMINI_API_KEY': ''})
    def test_item_question_returns_menu_details(self):
        response = self.client.post(
            '/api/chat/',
            {'message': 'What is Paneer Tikka?'},
            format='json',
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['suggested_item_ids'], [self.paneer_tikka.id])
        self.assertIn('Grilled paneer', response.data['answer'])

    @patch.dict('os.environ', {'GEMINI_API_KEY': 'test-key'})
    @patch('chat.views.genai.Client')
    def test_gemini_reply_is_used_and_unknown_suggestions_are_removed(self, client_class):
        client_class.return_value.models.generate_content.return_value.text = json.dumps({
            'answer': 'Paneer Tikka is a spicy grilled main.',
            'suggested_item_ids': [self.paneer_tikka.id, 999999],
        })

        response = self.client.post(
            '/api/chat/',
            {'message': 'Tell me about spicy vegetarian mains.'},
            format='json',
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['answer'], 'Paneer Tikka is a spicy grilled main.')
        self.assertEqual(response.data['suggested_item_ids'], [self.paneer_tikka.id])
