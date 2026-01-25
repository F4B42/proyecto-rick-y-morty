from services.rick_morty_api import get_characters_page, get_location_by_url, get_episode_by_url
from core.models import Location, Episode
from django.db import transaction
from datetime import datetime

def get_or_create_location(ref: dict):
    #ref = {"name": str, "url": str}
    if not ref or not ref.get("url"):
        return None
    
    data = get_location_by_url(ref["url"])
    if not data:
        return None
    
    location, _ = Location.objects.get_or_create(
        api_id=data["id"],
        defaults={
            "name": data["name"],
            "location_type": data["type"],
            "dimension": data["dimension"],
        }
    )
    return location

def get_or_create_episode(url: str):
    
    data = get_episode_by_url(url)
    #api_id = data["id"]

    episode, _ = Episode.objects.get_or_create(
        api_id=data["id"],
        defaults={
            "name": data["name"],
            "air_date": datetime.strptime(data["air_date"], "%B %d, %Y").date(),
            "episode_code": data["episode"],
        }
    )
    return episode