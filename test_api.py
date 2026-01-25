# test_api.py
import requests

url = "https://rickandmortyapi.com/api/character/1"
response = requests.get(url)

print(response.status_code)
print(response.json())
