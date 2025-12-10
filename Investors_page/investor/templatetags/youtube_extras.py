# investor/templatetags/youtube_extras.py
from django import template
from investor.models import extract_youtube_id

register = template.Library()

@register.filter
def youtube_id(url: str) -> str:
    return extract_youtube_id(url or "")

@register.filter
def youtube_watch(id_or_url: str) -> str:
    # Accept either a full url or an ID, normalize to /watch?v=
    vid = extract_youtube_id(id_or_url) or (id_or_url or "")
    return f"https://www.youtube.com/watch?v={vid}" if len(vid) == 11 else "#"
