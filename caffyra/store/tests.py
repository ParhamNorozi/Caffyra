from decimal import Decimal
from pathlib import Path
from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse
from .catalog import COFFEES, LOCATIONS
from .models import ContactMessage, NewsletterSubscriber, Order

class StorePageTests(TestCase):
    def test_core_pages_render(self):
        paths = ["home", "shop", "equipment", "journal", "locations", "about", "cart", "contact", "faq", "shipping", "privacy", "terms", "coffee_finder"]
        for name in paths:
            with self.subTest(name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
        self.assertContains(self.client.get(reverse("home")), "قهوهٔ تخصصی")
        manifest = self.client.get(reverse("route_manifest"))
        self.assertEqual(manifest.status_code, 200)
        self.assertIn("/coffee/", [item["path"] for item in manifest.json()["routes"]])

    def test_product_and_article_routes_render_and_invalid_slugs_404(self):
        self.assertEqual(self.client.get(reverse("product", kwargs={"slug": COFFEES[0]["id"]})).status_code, 200)
        self.assertEqual(self.client.get(reverse("product", kwargs={"slug": "not-real"})).status_code, 404)
        self.assertEqual(self.client.get(reverse("article", kwargs={"slug": "a-coffee-from-place"})).status_code, 200)
        self.assertEqual(self.client.get(reverse("article", kwargs={"slug": "missing-story"})).status_code, 404)

    def test_catalog_search_roast_process_and_price_filters(self):
        response = self.client.get(reverse("shop"), {"q": "بلوبری", "roast": "Light"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "هالو · اتیوپی")
        self.assertNotContains(response, "Caffyra · کلمبیا")
        response = self.client.get(reverse("shop"), {"process": "شسته", "max_price": "700000"})
        self.assertContains(response, "Caffyra · کلمبیا")
        self.assertNotContains(response, "هالو · اتیوپی")
        response = self.client.get(reverse("equipment"), {"q": "کتری", "sort": "price"})
        self.assertContains(response, "کتری کوپرلاین")
        self.assertNotContains(response, "آسیاب دستی فیلد")

    def test_locations_disclose_sample_data(self):
        response = self.client.get(reverse("locations"))
        self.assertContains(response, "نشانی نمونه")
        self.assertContains(response, "تهران،")
        self.assertContains(response, "۰۲۱-۵۵۵۰-۲۰۴۰")
        self.assertContains(response, "نقشهٔ مصور و مفهومی تهران")
        self.assertNotContains(response, "ساکرامنتو")
        self.assertNotContains(response, "دیویس")
        self.assertTrue(all(place["district"].startswith("تهران · ") for place in LOCATIONS))
        self.assertTrue(all(35.6 <= place["lat"] <= 35.9 and 51.2 <= place["lng"] <= 51.6 for place in LOCATIONS))
        self.assertEqual(self.client.get(reverse("locations"), {"q": "not-a-neighborhood"}).status_code, 200)

class StoreFlowTests(TestCase):
    def test_cart_quick_add_update_remove_and_clear(self):
        response = self.client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": "2"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session["caffyra_cart"][COFFEES[0]["id"]], 2)
        response = self.client.get(reverse("cart"))
        self.assertContains(response, "هالو · اتیوپی")
        self.assertContains(response, "1٬440٬000")
        self.client.post(reverse("update_cart"), {"action": "update", "product": COFFEES[0]["id"], "quantity": "3"})
        self.assertEqual(self.client.session["caffyra_cart"][COFFEES[0]["id"]], 3)
        self.client.post(reverse("update_cart"), {"action": "remove", "product": COFFEES[0]["id"]})
        self.assertEqual(self.client.session["caffyra_cart"], {})

    def test_quick_add_rejects_unknown_and_caps_quantity(self):
        self.assertEqual(self.client.post(reverse("add_to_cart", kwargs={"slug": "unknown"})).status_code, 404)
        self.client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": "999"})
        self.assertEqual(self.client.session["caffyra_cart"][COFFEES[0]["id"]], 20)

    def test_guest_checkout_creates_demo_order_and_clears_cart(self):
        self.client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": "1"})
        payload = {"full_name": "Test Guest", "email": "guest@example.test", "address": "1 Demo Lane", "city": "Sacramento", "region": "CA", "postal_code": "95814", "country": "United States", "delivery": "standard", "payment_method": "demo", "accepted_terms": "on"}
        response = self.client.post(reverse("checkout"), payload)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.get()
        self.assertEqual(order.email, "guest@example.test")
        self.assertEqual(order.total, Decimal("810000"))
        self.assertEqual(order.payment_method, "demo")
        self.assertEqual(order.items[0]["qty"], 1)
        self.assertEqual(self.client.session["caffyra_cart"], {})
        confirmation = self.client.get(reverse("order_confirmation", kwargs={"number": order.number}))
        self.assertEqual(confirmation.status_code, 200)
        self.assertEqual(confirmation.status_code, 200)

    def test_checkout_empty_cart_redirects_and_invalid_form_does_not_create_order(self):
        self.assertRedirects(self.client.get(reverse("checkout")), reverse("shop"))
        self.client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": 1})
        self.client.post(reverse("checkout"), {"email": "bad"})
        self.assertEqual(Order.objects.count(), 0)
        self.assertContains(self.client.get(reverse("checkout")), "نشانی تحویل")

    def test_checkout_shipping_display_uses_toman_amounts(self):
        self.client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": 1})
        response = self.client.get(reverse("checkout"))
        self.assertContains(response, 'data-free-threshold="1500000"')
        self.assertContains(response, "90٬000 تومان")
        self.assertContains(response, "۲۲۰٬۰۰۰ تومان")
        source = (Path(__file__).parent / "static" / "store" / "js" / "site.js").read_text(encoding="utf-8")
        self.assertIn("fee=express?220000:(subtotal>=threshold?0:90000)", source)
        self.assertIn("Intl.NumberFormat('fa-IR')", source)
        self.assertNotIn("دلار", source)

    def test_express_shipping_is_not_misrepresented_as_free(self):
        self.client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": 1})
        payload = {"full_name": "Test Guest", "email": "express@example.test", "address": "1 Demo Lane", "city": "Sacramento", "region": "CA", "postal_code": "95814", "country": "United States", "delivery": "express", "payment_method": "demo", "accepted_terms": "on"}
        self.client.post(reverse("checkout"), payload)
        order = Order.objects.get()
        self.assertEqual(order.shipping, Decimal("220000"))
        self.assertEqual(order.total, Decimal("940000"))

    def test_order_confirmation_requires_session_proof(self):
        order = Order.objects.create(email="guest@example.test", full_name="Guest", address="1 Demo", city="City", postal_code="1", items=[], subtotal=10, shipping=0, total=10)
        isolated = Client()
        self.assertEqual(isolated.get(reverse("order_confirmation", kwargs={"number": order.number})).status_code, 404)

    def test_quiz_scores_and_returns_recommendation(self):
        payload = {"flavor": "fruit", "roast": "Light", "brew": "Pour-over", "caffeine": "regular", "acidity": "bright", "sweetness": "high"}
        response = self.client.post(reverse("coffee_finder"), payload)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "هالو · اتیوپی")
        self.assertEqual(self.client.session["coffee_finder_result"], COFFEES[0]["id"])

    def test_newsletter_and_contact_persist_valid_data(self):
        response = self.client.post(reverse("newsletter"), {"email": "HELLO@example.test", "next": "/"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(NewsletterSubscriber.objects.filter(email="hello@example.test").exists())
        response = self.client.post(reverse("contact"), {"name": "Alex", "email": "alex@example.test", "subject": "Brew help", "message": "How fine should I grind?"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(self.client.post(reverse("contact"), {"email": "invalid"}).status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_register_login_account_logout(self):
        response = self.client.post(reverse("register"), {"username": "coffee-fan", "email": "fan@example.test", "password1": "TastyCoffee123!", "password2": "TastyCoffee123!"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="coffee-fan").exists())
        self.assertEqual(User.objects.get(username="coffee-fan").email, "fan@example.test")
        self.assertEqual(self.client.get(reverse("account")).status_code, 200)
        self.assertEqual(self.client.post(reverse("logout")).status_code, 302)

    def test_register_short_password_error_is_persian(self):
        response = self.client.post(reverse("register"), {"username": "length-user", "email": "length@example.test", "password1": "short", "password2": "short"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "گذرواژه باید دست‌کم ۸ نویسه داشته باشد.")
        self.assertNotContains(response, "This password is too short")

    def test_csrf_is_enforced_for_state_changing_routes(self):
        client = Client(enforce_csrf_checks=True)
        page = client.get(reverse("shop"))
        self.assertEqual(page.status_code, 200)
        self.assertIn("csrftoken", client.cookies)
        denied = client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": 1})
        self.assertEqual(denied.status_code, 403)
        token = client.cookies["csrftoken"].value
        accepted = client.post(reverse("add_to_cart", kwargs={"slug": COFFEES[0]["id"]}), {"quantity": 1, "csrfmiddlewaretoken": token})
        self.assertEqual(accepted.status_code, 302)

    def test_persian_rtl_markup(self):
        self.assertContains(self.client.get(reverse("home")), 'dir="rtl"')

class HealthTests(TestCase):
    def test_health_is_json(self):
        response = self.client.get(reverse("health"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")
