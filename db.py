import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).parent / 'pampas_agua.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts DATETIME DEFAULT CURRENT_TIMESTAMP,
        inputs TEXT,
        label TEXT,
        probability REAL,
        trend TEXT
    )
    ''')
    conn.commit()
    conn.close()

def save_prediction(inputs: dict, label: str, probability: float, trend: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO predictions (inputs, label, probability, trend) VALUES (?, ?, ?, ?)',
              (json.dumps(inputs), label, float(probability), trend))
    conn.commit()
    conn.close()

def list_recent(limit=50):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id, ts, inputs, label, probability, trend FROM predictions ORDER BY ts DESC LIMIT ?', (limit,))
    rows = c.fetchall()
    conn.close()
    results = []
    for r in rows:
        results.append({
            'id': r[0], 'ts': r[1], 'inputs': json.loads(r[2]), 'label': r[3], 'probability': r[4], 'trend': r[5]
        })
    return results
