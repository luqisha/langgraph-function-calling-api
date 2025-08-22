from django.test import TestCase
from chat.tools import get_current_weather


class WeatherTollTests(TestCase):
    def test_valid_city(self):
        response = get_current_weather("Dhaka")
        self.assertIn("temperature", response.lower())

    def test_invalid_city(self):
        response = get_current_weather("FakeCity")
        self.assertIn("couldn't find", response.lower())
