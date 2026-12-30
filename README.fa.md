<div dir="rtl" align="right">

# Caffyra

### قهوهٔ تخصصی، با دقت دم‌آوری‌شده.

فروشگاه مفهومی Django با رابط فارسی و راست‌چین برای قهوهٔ تخصصی، ابزار دم‌آوری و راهنمای قهوه.

[![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![رابط](https://img.shields.io/badge/رابط-فارسی%20%7C%20راست‌چین-orange)](#)

<p align="center">
  <a href="https://parhamnorozi.github.io/Caffyra/">
    <img src="docs/screenshots/caffyra-homepage.png" alt="پیش‌نمایش واقعی صفحهٔ اصلی Caffyra" width="100%">
  </a>
</p>

**[باز کردن ویترین پروژه در GitHub Pages](https://parhamnorozi.github.io/Caffyra/)** · **[خواندن README انگلیسی](README.md)**

</div>

---

## دربارهٔ پروژه

Caffyra یک فروشگاه مفهومی با Django است که برای قهوهٔ تخصصی و دم‌آوری خانگی طراحی شده. رابط سایت فارسی و راست‌چین است و از عکس‌های محلی پروژه استفاده می‌کند.

### امکانات

- فهرست قهوه و ابزار دم‌آوری با جست‌وجو، فیلتر، مرتب‌سازی و صفحه‌بندی
- صفحهٔ جزئیات محصول با عکس، علاقه‌مندی و سبد خرید مبتنی بر نشست
- آزمون انتخاب قهوه و مجلهٔ فارسی
- طراحی واکنش‌گرا با حالت روشن و تیره
- آزمون‌های Django برای صفحه‌ها، سبد خرید، علاقه‌مندی، ثبت‌نام و پرداخت آزمایشی

> **وضعیت فروش:** ثبت سفارش در نسخهٔ فعلی آزمایشی است. درگاه پرداخت یا سرویس واقعی ارسال متصل نیست. اطلاعات محصولات، تأمین و موقعیت‌ها نمونه هستند.

## اجرای محلی

Python 3.12 یا جدیدتر پیشنهاد می‌شود. ابتدا وارد پوشهٔ برنامه شوید:

```bash
cd caffyra
python -m venv .venv
```

ویندوز PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS و Linux:

```bash
source .venv/bin/activate
```

سپس وابستگی‌ها را نصب کنید و برنامه را اجرا کنید:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

مرورگر را روی `http://127.0.0.1:8000/` باز کنید.

## آزمون‌ها

از داخل پوشهٔ `caffyra/` اجرا کنید:

```bash
python manage.py check
python manage.py test
```

## عکس‌های محصولات

عکس محصولات در `caffyra/store/static/store/products/` قرار می‌گیرد. نام هر فایل باید با شناسهٔ محصول در `caffyra/store/catalog.py` یکسان باشد. برای نمونه، شناسهٔ `ethiopia-halo` به فایل `ethiopia-halo.jpg` نیاز دارد.

عکس‌های مجله و صفحه‌های محتوایی در `caffyra/store/static/store/photos/` هستند. فایل ویدئوی آغازین و پوستر آن در `caffyra/store/static/store/media/` قرار دارد.

## ویترین GitHub Pages و برنامهٔ Django

عکس بالای این صفحه به ویترین ایستای پروژه در [parhamnorozi.github.io/Caffyra](https://parhamnorozi.github.io/Caffyra/) وصل است. GitHub Pages فایل‌های ایستای HTML، CSS و JavaScript را میزبانی می‌کند؛ برنامهٔ Python/Django، فرم‌ها، سبد خرید و پرداخت روی آن اجرا نمی‌شوند. این نشانی فقط صفحهٔ معرفی و پیش‌نمایش است. برای اجرای فروشگاه تعاملی، برنامه را روی سرویس میزبانیِ پشتیبان Python قرار دهید.

راهنمای رسمی GitHub: [انتخاب شاخه و پوشهٔ انتشار](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [GitHub Pages چیست؟](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

## ساختار مهم پروژه

```text
Caffyra/
├── README.md
├── README.fa.md
├── docs/
│   ├── index.html                  # ویترین ایستای GitHub Pages
│   ├── COMMIT-GUIDE.md
│   └── screenshots/caffyra-homepage.png
└── caffyra/                        # برنامهٔ Django
    ├── caffyra/                    # تنظیمات و مسیرها
    ├── store/                      # کد برنامه، قالب‌ها و فایل‌های ایستا
    ├── manage.py
    └── requirements.txt
```

## مستندات و پیام‌های commit

- [راهنمای انگلیسی پیام‌های commit](docs/COMMIT-GUIDE.md)
- [مخزن پروژه در GitHub](https://github.com/ParhamNorozi/Caffyra)
