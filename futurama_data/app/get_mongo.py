from pymongo import MongoClient

#ansluter till lokal mongoclient
client = MongoClient("mongodb://localhost:1337")

def get_characters():
    #välj databas och samling
    db = client["futurama"]
    collection = db["characters"]

    for dokument in collection.find():
        print(dokument)
    collection.find("name")
    return dokument


def get_weather():
    # hämtar data från senaste dygn på arlanda och returnerar som lista
    db = client["weather"]
    col = db["Arlanda"]
    
    values = []
    
    for i in col.find():
        for val in i["value"]:
            print(val)
            values.append(val)
    
    return values

if __name__ == "__main__":
    val = get_weather()