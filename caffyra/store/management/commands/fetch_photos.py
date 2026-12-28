"""دانلود عکس‌های واقعی و آزاد از Wikimedia Commons:  python manage.py fetch_photos"""
import json
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.core.management.base import BaseCommand

from store.catalog import ALL_PRODUCTS, COFFEES
from store.photos import DIR

GROUPS = {"farm": "coffee plantation", "cherry": "coffee cherries branch", "beans": "roasted coffee beans",
          "cup": "cup of coffee", "roast": "coffee roaster machine", "brew": "pour over coffee"}
GEAR = {"french-press": "french press coffee", "moka-pot": "moka pot", "espresso-machine": "espresso machine",
        "hand-grinder": "manual coffee grinder", "gooseneck-kettle": "gooseneck kettle", "kinto-pour-over": "coffee dripper",
        "ceramic-cup": "ceramic coffee cup", "milk-frother": "milk frother", "scale": "coffee scale",
        "paper-filter": "coffee filter paper", "travel-mug": "travel mug", "tamper": "coffee tamper"}


def get(url):
    return urlopen(Request(url, headers={"User-Agent": "CaffyraShop/1.0 (local project)"}), timeout=40).read()


def search(query, limit):
    params = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 40,
              "gsrsearch": f"{query} filetype:bitmap", "prop": "imageinfo",
              "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1920}
    data = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urlencode(params)))
    pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    infos = [p["imageinfo"][0] for p in pages if p.get("imageinfo")]
    return [i for i in infos if i["mime"] == "image/jpeg" and i["width"] >= 1600][:limit]


class Command(BaseCommand):
    def handle(self, *args, **options):
        products = DIR.parent / "products"
        DIR.mkdir(exist_ok=True)
        credits_file = DIR / "credits.json"
        credits = json.loads(credits_file.read_text("utf8")) if credits_file.exists() else {}
        jobs = [(q, [DIR / f"{g}-{n}.jpg" for n in range(1, 9)]) for g, q in GROUPS.items()]
        jobs.append(("coffee beans", [products / f"{p['id']}.jpg" for p in COFFEES]))
        jobs += [(GEAR[p["id"]], [products / f"{p['id']}.jpg"]) for p in ALL_PRODUCTS if p["id"] in GEAR]
        for query, targets in jobs:
            try:
                for target, info in zip(targets, search(query, len(targets))):
                    if target.exists():
                        continue
                    target.write_bytes(get(info.get("thumburl") or info["url"]))
                    meta = info.get("extmetadata", {})
                    credits[target.name] = {"source": info["descriptionurl"],
                                            "license": meta.get("LicenseShortName", {}).get("value", "")}
                    self.stdout.write(f"OK {target.name}")
                    time.sleep(1)
            except Exception as error:
                self.stderr.write(f"{query}: {error}")
        credits_file.write_text(json.dumps(credits, ensure_ascii=False, indent=1), "utf8")
