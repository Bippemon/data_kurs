from flask import Flask
from app.get_mongo import get_characters

app = Flask(__name__)

@app.route("/")
def index():
    return "Index Page"

@app.route("/hello")
def hello():
    return "Hello, World!"

@app.route("/db")
def db():
    data = get_characters()
    return data