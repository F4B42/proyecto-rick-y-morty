# proyectorickymorty\characters\services.py
from services.rick_morty_api import get_characters_page
from core.services import get_or_create_location, get_or_create_episode
from characters.models import Character
from django.db import transaction

STATUS_MAP = {
    "Alive": "A",
    "Dead": "D",
    "unknown": "u"
}

GENDER_MAP = {
    "Female": "F",
    "Male": "M",
    "Genderless": "G",
    "unknown" : "u"
}

def fetch_characters(limit: int = 150):
    page = 1
    fetched = 0
    characters = []

    while fetched < limit:
        data = get_characters_page(page)
        results = data.get("results", [])

        if not results:
            break

        for c in results:
            if fetched >= limit:
                break
            characters.append(c)
            fetched += 1

        page += 1
    
    return characters

def load_characters(limit: int = 150):
    characters_data = fetch_characters(limit)
    created_count = 0

    with transaction.atomic():
        for c in characters_data:
            character, created = Character.objects.get_or_create(
                api_id=c["id"],
                defaults={
                    # datos del personaje
                    "name": c["name"],
                    "status": STATUS_MAP.get(c.get("status"), "u"),
                    "species": c["species"],
                    "subspecies": c.get("type") or None,
                    "gender": GENDER_MAP.get(c.get("gender"), "u"),
                    "image_url": c.get("image") or None,
                }
           )
            
            if created:
                # datos de otras tablas
                if c["origin"].get("url"):
                    character.origin = get_or_create_location(c["origin"])
                if c["location"].get("url"):
                    character.location = get_or_create_location(c["location"])
                episodes = []

                for episode_url in c["episode"]:
                    episodes.append(get_or_create_episode(episode_url))
                character.episodes.set(episodes)
                character.save()
                created_count += 1
    
    return created_count