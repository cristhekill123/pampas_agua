#!/usr/bin/env python
"""
Migrate predictions from SQLite to Supabase (Postgres).
Usage:
  1. Set environment variable: export DATABASE_URL="postgresql://user:password@host/dbname"
  2. Run: python scripts/migrate_sqlite_to_supabase.py
"""

import sqlite3
import psycopg2
import json
import os
from datetime import datetime

# Get DATABASE_URL from environment
DATABASE_URL = os.environ.get('DATABASE_URL')
if not DATABASE_URL:
    print("ERROR: DATABASE_URL environment variable not set.")
    print("Usage: export DATABASE_URL='postgresql://user:password@host/dbname'")
    exit(1)

# Path to local SQLite DB
SQLITE_PATH = 'pampas_agua.db'

if not os.path.exists(SQLITE_PATH):
    print(f"ERROR: {SQLITE_PATH} not found.")
    exit(1)

print(f"Starting migration from {SQLITE_PATH} to Supabase...")

try:
    # Connect to SQLite
    conn_sqlite = sqlite3.connect(SQLITE_PATH)
    c = conn_sqlite.cursor()
    
    # Fetch all predictions
    c.execute("SELECT id, ts, inputs, label, probability, trend FROM predictions")
    rows = c.fetchall()
    print(f"Found {len(rows)} predictions in SQLite.")
    
    # Connect to Supabase (Postgres)
    pg = psycopg2.connect(DATABASE_URL)
    pg_cur = pg.cursor()
    
    # Insert rows
    inserted = 0
    for r in rows:
        try:
            pg_cur.execute(
                """INSERT INTO public.predictions (id, ts, inputs, label, probability, trend) 
                   VALUES (%s, %s, %s, %s, %s, %s) 
                   ON CONFLICT (id) DO NOTHING""",
                (
                    r[0],
                    r[1],  # ts
                    json.loads(r[2]) if r[2] else None,  # inputs as JSONB
                    r[3],  # label
                    r[4],  # probability
                    r[5]   # trend
                )
            )
            inserted += 1
        except Exception as e:
            print(f"Error inserting row {r[0]}: {e}")
    
    pg.commit()
    pg_cur.close()
    pg.close()
    conn_sqlite.close()
    
    print(f"Migration complete! Inserted {inserted} predictions into Supabase.")
    
except Exception as e:
    print(f"Migration failed: {e}")
    exit(1)
