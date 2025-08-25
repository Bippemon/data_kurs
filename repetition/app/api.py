import requests

def get_futurama_characters():
    url = "https://distansakademin.github.io/api/futurama/characters"
    response = requests.get(url)
    data = response.json()
    
    print(f"Fetched {len(data)} characters from the API")
    
    return data
