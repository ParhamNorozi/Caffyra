from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from store import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("manus-routes.json", views.route_manifest, name="route_manifest"),
    path("photo-credits/", views.photo_credits, name="photo_credits"),
    path("health/", views.health, name="health"),
    path("", views.home, name="home"),
    path("coffee/", views.shop, name="shop"),
    path("equipment/", views.equipment, name="equipment"),
    path("product/<slug:slug>/", views.product_detail, name="product"),
    path("product/<slug:slug>/review/", views.submit_review, name="submit_review"),
    path("product/<slug:slug>/favorite/", views.toggle_favorite, name="toggle_favorite"),
    path("favorites/", views.favorites, name="favorites"),
    path("journal/", views.journal, name="journal"),
    path("journal/<slug:slug>/", views.article_detail, name="article"),
    path("coffee-finder/", views.quiz, name="coffee_finder"),
    path("locations/", views.locations, name="locations"),
    path("about/", views.about, name="about"),
    path("cart/", views.cart, name="cart"),
    path("cart/add/<slug:slug>/", views.add_to_cart, name="add_to_cart"),
    path("cart/update/", views.update_cart, name="update_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("order/<uuid:number>/", views.order_confirmation, name="order_confirmation"),
    path("contact/", views.contact, name="contact"),
    path("newsletter/", views.newsletter, name="newsletter"),
    path("faq/", views.faq, name="faq"),
    path("shipping/", views.shipping, name="shipping"),
    path("privacy/", views.legal, {"document": "privacy"}, name="privacy"),
    path("terms/", views.legal, {"document": "terms"}, name="terms"),
    path("account/login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("account/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("account/register/", views.register, name="register"),
    path("account/", views.account, name="account"),
]
