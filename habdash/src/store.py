import json, os, time, random
from datetime import datetime
DATA_DIR = os.path.expanduser('~/.habdash')
DB_FILE = os.path.join(DATA_DIR, 'habits.json')

DEFAULT_DB = { 'habits': [], 'entries': [] }

def ensure_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, 'w') as f:
            json.dump(DEFAULT_DB, f)

def load_db():
    ensure_db()
    with open(DB_FILE) as f:
        return json.load(f)

def save_db(db):
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2, ensure_ascii=False)
