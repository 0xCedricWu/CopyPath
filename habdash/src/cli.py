import argparse
from .store import load_db, save_db
from .utils import utcnow_iso
from datetime import datetime

def cmd_add(args):
    db = load_db()
    name = args.name.strip()
    if any(h['name']==name for h in db['habits']):
        print('habit exists')
        return
    db['habits'].append({'name': name, 'created_at': utcnow_iso()})
    save_db(db)
    print('added', name)

def cmd_list(args):
    db = load_db()
    for i,h in enumerate(db['habits'],1):
        print(f{i}.