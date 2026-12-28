from django.contrib import admin
from .models import ContactMessage, Favorite, NewsletterSubscriber, Order, ProductReview

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("number", "email", "total", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("email", "full_name", "number")
    readonly_fields = ("number", "created_at", "items")

@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "handled", "created_at")
    list_filter = ("handled", "created_at")
    search_fields = ("name", "email", "subject")

@admin.register(NewsletterSubscriber)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ("email", "active", "created_at")
    list_filter = ("active", "created_at")
    search_fields = ("email",)


@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ("product_slug", "user", "rating", "is_approved", "created_at")
    list_filter = ("is_approved", "rating", "created_at")
    search_fields = ("product_slug", "user__username", "comment")
    actions = ("approve_selected",)

    @admin.action(description="تأیید نظرهای انتخاب‌شده")
    def approve_selected(self, request, queryset):
        queryset.update(is_approved=True)


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("user", "product_slug", "created_at")
    search_fields = ("user__username", "product_slug")
