import requests

def get_futurama_characters():
    url = "https://distansakademin.github.io/api/futurama/characters"
    response = requests.get(url)
    data = response.json()
    print(f"Fetched {len(data)} characters from the API")
    return data

def get_futurama_episodes():
    url = "https://distansakademin.github.io/api/futurama/episodes/"
    response = requests.get(url)
    data = response.json()
    print(f"Fetched {len(data)} episodes from the API")
    return data

def get_api_data(url: str):
    response = requests.get(url)
    data = response.json()
    print(f"Fetched {len(data)} entries from the API")
    return data