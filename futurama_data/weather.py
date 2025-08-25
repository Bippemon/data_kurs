from app.api import get_api_data
from app.file_storage import store_weather_files
from app.mongo_db_storage import store_weather_mongodb
from app.get_mongo import get_weather

import requests
from datetime import datetime

def get_weather_smhi(station_id):
    # hämtar data från {station_id} under senaste dygnet
    url = f"https://opendata-download-metobs.smhi.se/api/version/1.0/parameter/1/station/{station_id}/period/latest-day/data.json"
    res = requests.get(url)
    data = res.json()
    name = data.get("station")
    print(name["name"])

    for d in data.get("value", []):
        time_unix = d["date"] / 1000
        date = datetime.fromtimestamp(time_unix).strftime("%Y-%m-%d %H:%M")
        temp = d["value"]
        
        print(f"{date} - temperatur: {temp}*C")
    
    return data


def scan(station_name):
    url = "https://opendata-download-metobs.smhi.se/api/version/1.0/parameter/1/station.json"
    res = requests.get(url)
    stations = res.json()["station"]
    
    counter = 0
    sthlm = []
    
    for s in stations:
        #print(f"Station: {s['name']}\nActive: {s['active']}\n")
        counter += 1
        if f"{station_name}" in s["name"].lower():
            sthlm.append(s)
    print(f"counter = {counter}")
    
    for s in sthlm:
        print(f"{s}\n")

if __name__ == "__main__":
    #hämta 
    data = get_weather_smhi(97400)
    #scan("uppsala")
    store_weather_files(data)
    store_weather_mongodb(data, "Arlanda")