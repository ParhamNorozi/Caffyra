import uuid

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Order(models.Model):
    number = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="orders")
    email = models.EmailField()
    full_name = models.CharField(max_length=120)
    address = models.CharField(max_length=220)
    city = models.CharField(max_length=90)
    region = models.CharField(max_length=90, blank=True)
    postal_code = models.CharField(max_length=24)
    country = models.CharField(max_length=80, default="ایران")
    items = models.JSONField(default=list)
    subtotal = models.DecimalField(max_digits=12, decimal_places=0)
    shipping = models.DecimalField(max_digits=12, decimal_places=0, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=0)
    payment_method = models.CharField(max_length=30, default="demo")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=30, default="demo-confirmed")

    def __str__(self):
        return f"سفارش Caffyra {self.number}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField(max_length=4000)
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.subject} — {self.email}"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.email


class Favorite(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="coffee_favorites")
    product_slug = models.SlugField(max_length=80)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("user", "product_slug"), name="unique_user_favorite_product")]
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.user} ♥ {self.product_slug}"


class ProductReview(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="coffee_reviews")
    product_slug = models.SlugField(max_length=80)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(max_length=1500)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("user", "product_slug"), name="unique_user_review_product")]
        ordering = ("-created_at",)

    def __str__(self):
        return f"نظر {self.product_slug} از {self.user}"
