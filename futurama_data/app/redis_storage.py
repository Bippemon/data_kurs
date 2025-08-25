import redis
import json


def store_characters_redis(character_data):
    r = redis.Redis(host="localhost", port=6379, db=0)
    for character in character_data:
        character_id = str(character["id"])
        data = json.dumps(character, indent=2)
        r.set(f"character:{character_id}", data)
    
    print("Saved characters to RedisDB")


def store_episodes_redis(episodes_data):
    r = redis.Redis(host="localhost", port=6379, db=0)
    for episode in episodes_data:
        episode_id = str(episode["id"])
        data = json.dumps(episode, indent=2)
        r.set(f"episode:{episode_id}", data)
    
    print("Saved episodes to RedisDB")

