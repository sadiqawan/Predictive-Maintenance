# collector_fake.py
import sqlite3
import time
import random
from model_utils import predict_failure

# Database setup
conn = sqlite3.connect("machine_data.db", check_same_thread=False)
c = conn.cursor()
c.execute("""
    CREATE TABLE IF NOT EXISTS sensor_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        temperature REAL,
        vibration REAL,
        pressure REAL,
        prediction INTEGER
    )
""")
conn.commit()

print("🚀 Fake Data Collector Started (no Arduino needed)")

while True:
    temp = round(random.uniform(40, 90), 2)
    vib = round(random.uniform(0.1, 5.0), 2)
    press = round(random.uniform(2.0, 10.0), 2)

    pred = predict_failure([temp, vib, press])

    c.execute("INSERT INTO sensor_data (timestamp, temperature, vibration, pressure, prediction) VALUES (datetime('now'), ?, ?, ?, ?)",
              (temp, vib, press, pred))
    conn.commit()

    print(f"[Saved] Temp={temp}, Vib={vib}, Press={press}, Pred={pred}")
    time.sleep(2)
