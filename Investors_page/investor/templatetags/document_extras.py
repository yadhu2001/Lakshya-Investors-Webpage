from django import template

register = template.Library()

@register.filter
def endswith(value, arg):
    """Check if string ends with a given suffix."""
    return value.lower().endswith(arg.lower())


from django import template
import os

register = template.Library()

@register.filter
def basename(value):
    return os.path.basename(value)
