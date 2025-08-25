from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
    host='mysql_db',
    user='root',
    password='example',
    database='mydb'
    )

@app.route("/")
def index():
    return "lyckades"

@app.route("/db")
def show_db():
    try:    
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM dogs")

        result = cursor.fetchall()
        
        cursor.close()
        connection.close()

        return render_template("index.html", dogs=result)

    except mysql.connector.Error as err:
        return f"fel vid anslutning: {err}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)