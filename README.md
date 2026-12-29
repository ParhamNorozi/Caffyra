<div align="center">

# Caffyra

### Specialty coffee, thoughtfully brewed.

A Persian-language Django storefront concept for specialty coffee, brewing equipment, coffee guides, and a calm shopping experience.

[![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Language](https://img.shields.io/badge/Interface-Persian%20%7C%20RTL-orange)](#)

<p align="center">
  <a href="https://parhamnorozi.github.io/caffyra/">
    <img src="docs/screenshots/caffyra-homepage.png"
         alt="پیش‌نمایش صفحهٔ اصلی Caffyra"
         width="100%">
  </a>
</p>
**[Open the GitHub Pages showcase](https://parhamnorozi.github.io/caffyra/)** · **[Read this page in Persian](README.fa.md)**

</div>

---

## About the project

Caffyra is a Django storefront concept built around specialty coffee and home brewing. The interface is Persian-first and right-to-left, with locally stored product and editorial photography.

### Features

- Coffee and brewing-equipment catalogues with search, filters, sorting, and pagination
- Product details, local product photography, favorites, and session-based shopping cart
- Coffee finder quiz and Persian coffee journal
- Responsive layout with light and dark themes
- Django tests for core pages, cart flows, favorites, registration, and checkout

> **Demo status:** Checkout records a demo order only. No payment provider or real shipping service is connected. Product, sourcing, and location information is sample content.

## Run locally

Python 3.12 or later is recommended.

```bash
# 1. Create and activate a virtual environment
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Prepare the local database
python manage.py migrate

# 4. Start the development server
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Run checks and tests

```bash
python manage.py check
python manage.py test
```

## Product photography

Product images live in `store/static/store/products/`. Each image filename must match the product `id` in `store/catalog.py`. For example, product id `ethiopia-halo` uses `ethiopia-halo.jpg`.

Article and editorial photographs live in `store/static/store/photos/`. The opening coffee video and its poster live in `store/static/store/media/`.

## GitHub Pages and the Django app

The screenshot above links to the static project showcase at `https://parhamnorozi.github.io/caffyra/`. Enable it in the repository settings under **Settings → Pages** by selecting the `main` branch and the `/docs` folder. See GitHub's official guides for [publishing from a branch](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) and [how Pages works](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages).

GitHub Pages serves static HTML, CSS, and JavaScript. It cannot run this Django application, process forms, or provide a working cart and checkout. To run the full interactive site, deploy the Django app to a Python hosting service and connect that deployment URL to the showcase.

## Project structure

```text
caffyra/
├── caffyra/                 # Django settings, URLs, ASGI and WSGI
├── store/                   # Catalogue, views, models, templates and tests
│   └── static/store/
│       ├── products/         # Product images named by product id
│       ├── photos/           # Journal and editorial photography
│       └── media/            # Opening video and poster
├── docs/                     # GitHub Pages project showcase and screenshot
├── .github/workflows/        # Automated Django checks and tests
├── manage.py
└── requirements.txt
```

## Documentation and commits

- [Persian README](README.fa.md)
- [Commit guide with English commit messages](docs/COMMIT-GUIDE.md)

## Credits

Photography credits are recorded in the project’s photo-credit page and local assets. The Caffyra name and interface are part of this project. No third-party payment integration is included.
