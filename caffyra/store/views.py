from decimal import Decimal
from uuid import UUID
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .catalog import ALL_PRODUCTS, ARTICLES, COFFEES, EQUIPMENT, LOCATIONS, article_by_slug, product_by_slug
from .forms import CatalogFilterForm, CheckoutForm, CoffeeQuizForm, ContactForm, NewsletterForm, ProductReviewForm, RegistrationForm
from .models import ContactMessage, Favorite, NewsletterSubscriber, Order, ProductReview

FREE_SHIPPING = Decimal("1500000")

def health(request):
    return JsonResponse({"status": "ok", "application": "caffyra-roasters"})

def route_manifest(request):
    return JsonResponse({"routes": [
        {"path": "/", "title": "خانه"}, {"path": "/coffee/", "title": "قهوه"},
        {"path": "/equipment/", "title": "ابزار دم‌آوری"}, {"path": "/product/:slug/", "title": "محصول"},
        {"path": "/product/:slug/review/", "title": "ثبت نظر"}, {"path": "/favorites/", "title": "علاقه‌مندی‌ها"},
        {"path": "/coffee-finder/", "title": "پیداکنندهٔ قهوه"}, {"path": "/journal/", "title": "ژورنال"},
        {"path": "/journal/:slug/", "title": "مقاله"}, {"path": "/locations/", "title": "کافه‌ها"},
        {"path": "/about/", "title": "داستان ما"}, {"path": "/cart/", "title": "سبد خرید"},
        {"path": "/checkout/", "title": "ثبت سفارش"}, {"path": "/contact/", "title": "تماس"},
        {"path": "/faq/", "title": "پرسش‌های رایج"}, {"path": "/shipping/", "title": "ارسال"},
        {"path": "/privacy/", "title": "حریم خصوصی"}, {"path": "/terms/", "title": "شرایط استفاده"},
        {"path": "/account/login/", "title": "ورود"}, {"path": "/account/register/", "title": "ثبت‌نام"},
        {"path": "/account/", "title": "حساب کاربری"},
    ]})

def home(request):
    return render(request, "store/home.html", {"featured_coffees": [p for p in COFFEES if p["featured"]], "featured_gear": [p for p in EQUIPMENT if p["featured"]], "articles": ARTICLES[:3], "locations": LOCATIONS[:2]})

def shop(request):
    form = CatalogFilterForm(request.GET or None)
    products = list(COFFEES)
    if form.is_valid():
        data = form.cleaned_data
        query = data.get("q", "").lower().strip()
        if query:
            products = [p for p in products if query in " ".join([p["name"], p["origin"], p["description"], " ".join(p["tasting"])]).lower()]
        if data.get("roast"):
            products = [p for p in products if p["roast"] == data["roast"]]
        if data.get("process"):
            products = [p for p in products if data["process"].lower() in p["process"].lower()]
        if data.get("max_price") is not None:
            products = [p for p in products if Decimal(str(p["price"])) <= data["max_price"]]
        sorting = data.get("sort") or "featured"
        if sorting == "price": products.sort(key=lambda p: p["price"])
        elif sorting == "price-desc": products.sort(key=lambda p: p["price"], reverse=True)
        elif sorting == "name": products.sort(key=lambda p: p["name"])
        else: products.sort(key=lambda p: not p["featured"])
    page_obj = Paginator(products, 9).get_page(request.GET.get("page"))
    return render(request, "store/shop.html", {"page_obj": page_obj, "products": page_obj.object_list, "filter_form": form, "page_title": "قهوه‌هایی که با دقت انتخاب شده‌اند", "kind": "coffee", "result_count": len(products)})

def equipment(request):
    form = CatalogFilterForm(request.GET or None)
    products = list(EQUIPMENT)
    if form.is_valid():
        data = form.cleaned_data
        query = data.get("q", "").lower().strip()
        if query: products = [p for p in products if query in (p["name"] + " " + p["description"]).lower()]
        if data.get("max_price") is not None: products = [p for p in products if Decimal(str(p["price"])) <= data["max_price"]]
        if data.get("sort") == "price": products.sort(key=lambda p: p["price"])
        elif data.get("sort") == "price-desc": products.sort(key=lambda p: p["price"], reverse=True)
        elif data.get("sort") == "name": products.sort(key=lambda p: p["name"])
    page_obj = Paginator(products, 9).get_page(request.GET.get("page"))
    return render(request, "store/shop.html", {"page_obj": page_obj, "products": page_obj.object_list, "filter_form": form, "page_title": "ابزارهایی برای یک فنجان بهتر", "kind": "equipment", "result_count": len(products)})

def product_detail(request, slug):
    product = product_by_slug(slug)
    if not product: raise Http404("Product not found")
    related = [p for p in (EQUIPMENT if product in COFFEES else COFFEES)[:3]]
    reviews = ProductReview.objects.filter(product_slug=slug, is_approved=True).select_related("user")
    own_review = ProductReview.objects.filter(product_slug=slug, user=request.user).first() if request.user.is_authenticated else None
    is_favorite = Favorite.objects.filter(user=request.user, product_slug=slug).exists() if request.user.is_authenticated else slug in request.session.get("caffyra_favorites", [])
    return render(request, "store/product.html", {"product": product, "related": related, "reviews": reviews, "own_review": own_review, "review_form": ProductReviewForm(), "is_favorite": is_favorite})

@require_POST
def toggle_favorite(request, slug):
    product = product_by_slug(slug)
    if not product: raise Http404("محصول پیدا نشد")
    if request.user.is_authenticated:
        obj, created = Favorite.objects.get_or_create(user=request.user, product_slug=slug)
        if not created: obj.delete()
    else:
        favorites = request.session.get("caffyra_favorites", [])
        favorites = [value for value in favorites if value in {item["id"] for item in ALL_PRODUCTS}]
        if slug in favorites: favorites.remove(slug)
        else: favorites.append(slug)
        request.session["caffyra_favorites"] = favorites
    messages.success(request, "علاقه‌مندی‌ها به‌روز شد.")
    return redirect("product", slug=slug)

def favorites(request):
    if request.user.is_authenticated:
        slugs = list(request.user.coffee_favorites.values_list("product_slug", flat=True))
    else:
        slugs = request.session.get("caffyra_favorites", [])
    items = [product_by_slug(slug) for slug in slugs]
    return render(request, "store/favorites.html", {"products": [item for item in items if item]})

@login_required
@require_POST
def submit_review(request, slug):
    product = product_by_slug(slug)
    if not product or product not in COFFEES: raise Http404("قهوه پیدا نشد")
    form = ProductReviewForm(request.POST)
    if form.is_valid():
        ProductReview.objects.update_or_create(user=request.user, product_slug=slug, defaults={"rating": form.cleaned_data["rating"], "comment": form.cleaned_data["comment"], "is_approved": False})
        messages.success(request, "نظر شما ثبت شد و پس از بازبینی نمایش داده می‌شود.")
    else:
        messages.error(request, "لطفاً امتیاز و متن نظر را بررسی کنید.")
    return redirect("product", slug=slug)

@require_POST
def add_to_cart(request, slug):
    product = product_by_slug(slug)
    if not product: raise Http404("Product not found")
    cart = request.session.get("caffyra_cart", {})
    try: quantity = max(1, min(20, int(request.POST.get("quantity", "1"))))
    except (TypeError, ValueError): quantity = 1
    cart[slug] = min(20, int(cart.get(slug, 0)) + quantity)
    request.session["caffyra_cart"] = cart
    count = sum(cart.values())
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse({"ok": True, "count": count, "message": f"{product['name']} به سبدت اضافه شد ☕"})
    messages.success(request, f"{product['name']} به سبدت اضافه شد ☕")
    return redirect(request.POST.get("next") or "cart")

@require_POST
def update_cart(request):
    cart = request.session.get("caffyra_cart", {})
    action = request.POST.get("action")
    slug = request.POST.get("product")
    if action == "clear":
        cart = {}
    elif slug in cart:
        if action == "remove": cart.pop(slug, None)
        elif action == "update":
            try: cart[slug] = max(1, min(20, int(request.POST.get("quantity", "1"))))
            except (ValueError, TypeError): messages.error(request, "تعداد را درست وارد کن.")
    request.session["caffyra_cart"] = cart
    request.session.modified = True
    messages.success(request, "سبدت به‌روز شد.")
    return redirect("cart")

def cart_data(request):
    raw = request.session.get("caffyra_cart", {})
    rows, subtotal = [], Decimal("0.00")
    for slug, quantity in raw.items():
        product = product_by_slug(slug)
        if not product: continue
        qty = max(1, min(20, int(quantity)))
        total = Decimal(str(product["price"])) * qty
        subtotal += total
        rows.append({"product": product, "quantity": qty, "line_total": total})
    shipping = Decimal("0.00") if subtotal >= FREE_SHIPPING or not rows else Decimal("90000")
    return rows, subtotal, shipping, subtotal + shipping

def cart(request):
    rows, subtotal, shipping, total = cart_data(request)
    return render(request, "store/cart.html", {"rows": rows, "subtotal": subtotal, "shipping": shipping, "total": total, "free_shipping": FREE_SHIPPING, "remaining": max(Decimal("0.00"), FREE_SHIPPING - subtotal)})

@transaction.atomic
def checkout(request):
    rows, subtotal, standard_shipping, _ = cart_data(request)
    if not rows:
        messages.info(request, "سبدت خالی است؛ اول یک قهوه انتخاب کن.")
        return redirect("shop")
    form = CheckoutForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        delivery = form.cleaned_data["delivery"]
        shipping = Decimal("220000") if delivery == "express" else (Decimal("0.00") if subtotal >= FREE_SHIPPING else Decimal("90000"))
        line_items = [{"id": r["product"]["id"], "name": r["product"]["name"], "qty": r["quantity"], "price": str(r["product"]["price"]), "line_total": str(r["line_total"])} for r in rows]
        values = form.cleaned_data
        order = Order.objects.create(user=request.user if request.user.is_authenticated else None, email=values["email"], full_name=values["full_name"], address=values["address"], city=values["city"], region=values["region"], postal_code=values["postal_code"], country=values["country"], items=line_items, subtotal=subtotal, shipping=shipping, total=subtotal + shipping, payment_method="demo")
        request.session["caffyra_cart"] = {}
        request.session["last_order"] = str(order.number)
        return redirect("order_confirmation", number=order.number)
    return render(request, "store/checkout.html", {"form": form, "rows": rows, "subtotal": subtotal, "shipping": standard_shipping, "total": subtotal + standard_shipping})

def order_confirmation(request, number):
    order = get_object_or_404(Order, number=number)
    if order.user_id and order.user_id != request.user.id and request.session.get("last_order") != str(order.number): raise Http404
    if not order.user_id and request.session.get("last_order") != str(order.number): raise Http404
    return render(request, "store/order_complete.html", {"order": order})

def quiz(request):
    recommendation = None
    form = CoffeeQuizForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        answers = form.cleaned_data
        candidates = [p for p in COFFEES if p["caffeine"] == answers["caffeine"]]
        if not candidates: candidates = [p for p in COFFEES if p["caffeine"] == "decaf"]
        def score(product):
            return sum([product["flavor"] == answers["flavor"], product["roast"] == answers["roast"], answers["brew"] in product["brew"], product["acidity"] == answers["acidity"], product["sweetness"] == answers["sweetness"], product["caffeine"] == answers["caffeine"]])
        recommendation = max(candidates, key=score)
        request.session["coffee_finder_result"] = recommendation["id"]
        request.session["coffee_finder_answers"] = answers
        request.session.modified = True
    return render(request, "store/quiz.html", {"form": form, "recommendation": recommendation})

def locations(request):
    query = request.GET.get("q", "").strip().lower()
    matches = [place for place in LOCATIONS if not query or query in (place["district"] + place["name"]).lower()]
    return render(request, "store/locations.html", {"locations": matches, "query": request.GET.get("q", "")})

def journal(request):
    category = request.GET.get("category", "")
    articles = [article for article in ARTICLES if not category or article["category"] == category]
    return render(request, "store/journal.html", {"articles": articles, "categories": sorted({a["category"] for a in ARTICLES}), "active_category": category})

def article_detail(request, slug):
    article = article_by_slug(slug)
    if not article: raise Http404("Article not found")
    return render(request, "store/article.html", {"article": article, "related": [a for a in ARTICLES if a["slug"] != slug][:2]})

def about(request):
    return render(request, "store/about.html")

@require_POST
def newsletter(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        _, created = NewsletterSubscriber.objects.get_or_create(email=form.cleaned_data["email"].lower())
        messages.success(request, "You're on the list. Look out for a note from Lumen." if created else "You're already on the list.")
    else: messages.error(request, "Enter a valid email address to join the list.")
    return redirect(request.POST.get("next") or "home")

def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        ContactMessage.objects.create(**form.cleaned_data)
        messages.success(request, "Thanks for reaching out. This demo stored your note locally.")
        return redirect("contact")
    return render(request, "store/contact.html", {"form": form})

def faq(request):
    return render(request, "store/faq.html")

def shipping(request):
    return render(request, "store/shipping.html")

def legal(request, document):
    if document not in ("privacy", "terms"): raise Http404
    return render(request, "store/legal.html", {"document": document})

def register(request):
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your Lumen account is ready.")
        return redirect("account")
    return render(request, "registration/register.html", {"form": form})

@login_required
def account(request):
    orders = request.user.orders.order_by("-created_at")[:20]
    return render(request, "store/account.html", {"orders": orders})


def photo_credits(request):
    import json
    from .photos import DIR
    file = DIR / "credits.json"
    items = json.loads(file.read_text("utf8")) if file.exists() else {}
    return render(request, "store/credits.html", {"items": items})
