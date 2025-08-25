import mysql.connector

def connect_to_mysql():
    conn = mysql.connector.connect(
        host="localhost", user="user", password="password", database="futurama", port=1338
    )
    cursor = conn.cursor()
    return conn, cursor

def reset_table_characters(cursor):
    # characters table
    cursor.execute("DROP TABLE IF EXISTS characters")
    cursor.execute("""CREATE TABLE characters (
        id INT PRIMARY KEY,
        first_name VARCHAR(100),
        last_name VARCHAR(100),
        image_url TEXT
        )""")

def reset_table_episodes(cursor):
    # episodes table
    cursor.execute("DROP TABLE IF EXISTS episodes")
    cursor.execute("""CREATE TABLE episodes (
        id INT PRIMARY KEY,
        title VARCHAR(255),
        writers TEXT,
        description TEXT
        )""")

def insert_characters(character_data, conn, cursor):
    for character in character_data:
        cursor.execute("INSERT INTO characters (id, first_name, last_name, image_url) VALUES(%s, %s, %s, %s)",
        (
            character["id"],
            character["name"]["first"],
            character["name"]["last"],
            character["images"]["main"]
        ),
        )
    conn.commit()
    print("Saved character data to MySQL")

def insert_episodes(episodes_data, conn, cursor):
    for episode in episodes_data:
        cursor.execute("INSERT INTO episodes (id, title, writers, description) VALUES(%s, %s, %s, %s)",
        (
            episode["id"],
            episode["title"],
            episode["writers"],
            episode["desc"]
        ),
        )
    conn.commit()
    print("Saved episode data to MySQL")

def store_characters_in_mysql(character_data):
    conn, cursor = connect_to_mysql()
    
    reset_table_characters(cursor)
    
    insert_characters(character_data, conn, cursor)
    
    cursor.close()
    conn.close()
    print("Closed MySQL connection")
    
    
def store_episodes_in_mysql(episodes_data):
    conn, cursor = connect_to_mysql()
    
    reset_table_episodes(cursor)
    
    insert_episodes(episodes_data, conn, cursor)
    
    cursor.close()
    conn.close()
    print("Closed MySQL connection")