import json

with open("file.json", "r") as f:
    text = json.load(f)
    print(text)