import argparse
from .store import load_db, save_db
from .utils import utcnow_iso


def cmd_add(args):
    db = load_db()
    name = args.name.strip()
    if any(h['name'] == name for h in db['habits']):
        print('habit exists')
        return
    db['habits'].append({'name': name, 'created_at': utcnow_iso()})
    save_db(db)
    print('added', name)


def cmd_list(args):
    db = load_db()
    for i, h in enumerate(db['habits'], 1):
        created = h.get('created_at', '')
        print(f"{i}. {h['name']}  [since {created}]")


def cmd_done(args):
    db = load_db()
    name = args.name.strip()
    if not any(h['name'] == name for h in db['habits']):
        print('unknown habit')
        return
    db['entries'].append({'name': name, 'ts': utcnow_iso()})
    save_db(db)
    print('done', name)


def cmd_stats(args):
    db = load_db()
    cnt = {}
    for e in db['entries']:
        cnt[e['name']] = cnt.get(e['name'], 0) + 1
    for k, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"{k}: {v}")


def main():
    p = argparse.ArgumentParser(prog='habdash')
    sub = p.add_subparsers(dest='cmd')
    a = sub.add_parser('add'); a.add_argument('name'); a.set_defaults(func=cmd_add)
    l = sub.add_parser('list'); l.set_defaults(func=cmd_list)
    d = sub.add_parser('done'); d.add_argument('name'); d.set_defaults(func=cmd_done)
    s = sub.add_parser('stats'); s.set_defaults(func=cmd_stats)
    args = p.parse_args()
    if hasattr(args, 'func'):
        args.func(args)
    else:
        p.print_help()
