from app.api import get_futurama_characters, get_futurama_episodes, get_api_data
from app.file_storage import store_character_files, store_episode_files, store_any_files
from app.mongo_db_storage import store_characters_in_mongodb, store_episodes_in_mongodb, store_any_in_mongodb
from app.mysql_storage import store_characters_in_mysql, store_episodes_in_mysql
from app.redis_storage import store_characters_redis, store_episodes_redis'

def main():
    #character_data = get_futurama_characters()
    #episodes_data = get_futurama_episodes()
    
    character_data = get_api_data("https://distansakademin.github.io/api/futurama/characters/")
    episodes_data = get_api_data("https://distansakademin.github.io/api/futurama/episodes/")
    
    #store_character_files(character_data)
    #store_episode_files(episodes_data)
    store_any_files(character_data, "characters")
    store_any_files(episodes_data, "episodes")
    
    store_characters_redis(character_data)
    store_episodes_redis(episodes_data)
    
    #store_characters_in_mongodb(character_data)
    #store_episodes_in_mongodb(episodes_data)
    store_any_in_mongodb(character_data, "characters")
    store_any_in_mongodb(episodes_data, "episodes")
    
    store_characters_in_mysql(character_data)
    store_episodes_in_mysql(episodes_data)


if __name__ == "__main__":
    main()
