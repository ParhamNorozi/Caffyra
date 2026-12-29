from django.conf import settings
from .models import Favorite


def store_context(request):
    cart = request.session.get("caffyra_cart", {})
    if request.user.is_authenticated:
        favorite_count = request.user.coffee_favorites.count()
    else:
        favorite_count = len(request.session.get("caffyra_favorites", []))
    return {
        "cart_count": sum(int(qty) for qty in cart.values()),
        "favorite_count": favorite_count,
        "supported_languages": settings.LANGUAGES,
        "brand_name": "Caffyra",
        "free_shipping_threshold": 1500000,
    }
