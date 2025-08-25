from pymongo import MongoClient

def store_characters_in_mongodb(character_data):
    mongo_client = MongoClient("mongodb://localhost:1337")
    mongo_db = mongo_client["futurama"]
    mongo_col = mongo_db["characters"]
    mongo_col.delete_many({})
    mongo_col.insert_many(character_data)
    
    print("Saved character data to MongoDB")
    
    
def store_episodes_in_mongodb(episodes_data):
    mongo_client = MongoClient("mongodb://localhost:1337")
    mongo_db = mongo_client["futurama"]
    mongo_col = mongo_db["episodes"]
    mongo_col.delete_many({})
    mongo_col.insert_many(episodes_data)
    
    print("Saved episodes data to MongoDB")
    
def store_any_in_mongodb(data, name:str):
    mongo_client = MongoClient("mongodb://localhost:1337")
    mongo_db = mongo_client["futurama"]
    mongo_col = mongo_db[f"{name}"]
    mongo_col.delete_many({})
    mongo_col.insert_many(data)
    
    print(f"Saved {name} data to MongoDB")


def store_weather_mongodb(data, name:str):
    mongo_client = MongoClient("mongodb://localhost:1337")
    mongo_db = mongo_client["weather"]
    mongo_col = mongo_db[f"{name}"]
    mongo_col.delete_many({})
    data = [data]
    mongo_col.insert_many(data)