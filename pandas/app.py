from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

def get_chords():
    df = pd.read_csv("chord-fingers.csv", sep=";")
    
    chord_types = df["CHORD_TYPE"].value_counts()
    df_chords = chord_types.reset_index()
    df_chords.columns = ["CHORD_TYPE", "COUNT"]
    
    return df_chords


@app.route('/')
def index():
    df = get_chords()
    
    os.makedirs("static", exist_ok=True)
    
    plt.figure(figsize=(10, 6))
    plt.bar(df["CHORD_TYPE"], df["COUNT"], color="skyblue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('static/bar.png')
    plt.close()
    
    return render_template("index.html", diagram_path=("static/bar.png"))


if __name__ == "__main__":
    app.run(debug=True)