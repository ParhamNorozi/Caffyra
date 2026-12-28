# Caffyra ☕
## اجرا در PyCharm / ترمینال
    python -m venv .venv
    .venv\Scripts\activate        (مک/لینوکس: source .venv/bin/activate)
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

## دیپلوی
متغیرهای محیطی: DJANGO_SECRET_KEY، DJANGO_DEBUG=0، DJANGO_ALLOWED_HOSTS=دامنه‌ات، و در صورت نیاز DATABASE_URL.
سپس `migrate` و `collectstatic --noinput` و `gunicorn caffyra.wsgi` (یا Dockerfile).

## قبل از فروش واقعی
- پرداخت فعلاً آزمایشی است؛ درگاه (مثلاً زرین‌پال) وصل نشده.
- عکس واقعی محصول: store/static/store/products/<id>.jpg (جای تصویر SVG را می‌گیرد).
- محصولات در store/catalog.py تعریف شده‌اند.
