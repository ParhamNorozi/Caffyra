from pathlib import Path

DIR = Path(__file__).parent / "static/store/photos"


def photo(key):
    """'farm-1:13' -> عکس واقعی farm-1.jpg و اگر دانلود نشده بود، تصویر art/13.svg"""
    name, _, art = key.partition(":")
    if (DIR / f"{name}.jpg").exists():
        return f"/static/store/photos/{name}.jpg"
    return f"/static/store/art/{art or 0}.svg"
