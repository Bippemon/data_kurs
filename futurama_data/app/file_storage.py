import os
import json

def store_character_files(character_data):
    os.makedirs("output/characters", exist_ok=True)
    
    for character in character_data:
        with open(f"output/characters/{character['id']}.json", "w", encoding='utf-8') as f:
            json.dump(character, f, indent=2)
            
    print("Saved character data to output/characters directory")
    
def store_episode_files(episodes_data):
    os.makedirs("output/episodes", exist_ok=True)
    
    for episode in episodes_data:
        with open(f"output/episodes/{episode['id']}.json", "w", encoding='utf-8') as f:
            json.dump(episode, f, indent=2)
            
    print("Saved episode data to output/episodes directory")


def store_any_files(data, file_name:str):
    os.makedirs(f"output/{file_name}", exist_ok=True)
    
    for i in data:
        with open(f"output/{file_name}/{i['id']}.json", "w", encoding='utf-8') as f:
            json.dump(i, f, indent=2)
            
    print(f"Saved data to output/{file_name} directory")


def store_weather_files(data):
    pass
    os.makedirs("output/weather", exist_ok=True)
    
    #for d in data:
    name = data["station"]["name"][:5]
    with open(f"output/weather/{name}.json", "w", encoding="utf-8") as f:
        json.dump(data["value"], f, indent=2)