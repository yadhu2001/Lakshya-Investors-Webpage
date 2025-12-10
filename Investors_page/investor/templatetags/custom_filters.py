# investor/templatetags/custom_filters.py
from django import template

register = template.Library()

@register.filter
def startswith(text, starts):
    try:
        return str(text).startswith(starts)
    except Exception:
        return False
