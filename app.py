# app.py
from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def get_data():
    conn = sqlite3.connect("machine_data.db")
    c = conn.cursor()
    c.execute("SELECT * FROM sensor_data ORDER BY id DESC LIMIT 20")
    rows = c.fetchall()
    conn.close()
    return rows

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/data")
def data():
    rows = get_data()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(debug=True)
