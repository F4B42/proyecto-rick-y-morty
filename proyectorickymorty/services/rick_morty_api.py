# proyectorickymorty\rick_morty_api.py
import requests

BASE_URL = "https://rickandmortyapi.com/api/"

def get_characters_page(page: int):
    url = f"{BASE_URL}character?page={page}"
    response = requests.get(url)
    response.raise_for_status # ERROR WARNING
    
    return response.json()

#def get_character(character_id: int):
#    url = f"{BASE_URL}character/{character_id}"
#    response = requests.get(url)

#    response.raise_for_status() # ERROR
#    return response.json()

def get_location_by_url(location_url: str):
    if not location_url:
        return None
    
    response = requests.get(location_url)
    response.raise_for_status() # ERROR
    return response.json()


#def get_location_by_id(location_id: int):
#    url = f"{BASE_URL}location/{location_id}"
#    
#    return get_location_by_url(url)

def get_episode_by_url(episode_url: str):
    response = requests.get(episode_url)
    response.raise_for_status() # ERROR
    return response.json()

#def get_episode_by_id(episode_id: int):
#    url = f"{BASE_URL}episode/{episode_id}"
#
#    return get_episode_by_url(url)
    