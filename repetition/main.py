from app.api import get_futurama_characters
from app.file_storage import store_character_files
from app.mongo_db_storage import store_characters_in_mongodb

def main():
    data = get_futurama_characters()
    store_character_files(data)
    store_characters_in_mongodb(data)
    
    print("Main done")

if __name__ == "__main__":
    main()