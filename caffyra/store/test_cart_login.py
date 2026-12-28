from django.contrib.auth.models import User
from django.test import TestCase


class CartSurvivesAuth(TestCase):
    def test_login_keeps_cart(self):
        User.objects.create_user("sara", password="Qahve!12345")
        self.client.post("/cart/add/moka-pot/", {"quantity": 2})
        self.client.post("/account/login/", {"username": "sara", "password": "Qahve!12345"})
        self.assertEqual(self.client.session["caffyra_cart"], {"moka-pot": 2})
