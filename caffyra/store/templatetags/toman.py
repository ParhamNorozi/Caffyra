from django import template

from store.photos import photo

register = template.Library()


@register.filter
def toman(value):
    return f"{int(value):,}".replace(",", "٬")


@register.filter
def fa_roast(value):
    return {"Light": "روشن", "Medium": "متوسط", "Medium-Dark": "متوسط رو به تیره", "Dark": "تیره"}.get(value, value)


register.filter("photo", photo)
