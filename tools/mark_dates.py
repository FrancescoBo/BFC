#!/usr/bin/env python3
"""Segna le date verificate (3 fonti concordi): campo "date_verified": true nella partita.
Uso: python3 tools/mark_dates.py ids.txt   (un id per riga; aggiunge, non toglie)."""
import json, sys, glob, os
ids = set(open(sys.argv[1]).read().split())
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
n = tot = 0
for f in sorted(glob.glob(os.path.join(root, 'data/seasons/*.json'))):
    raw = open(f, encoding='utf-8').read()
    d = json.loads(raw); changed = False
    for m in d['matches']:
        if m['id'] in ids and not m.get('date_verified'):
            m['date_verified'] = True; changed = True; n += 1
        tot += bool(m.get('date_verified'))
    if changed:
        open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
print('segnate', n, '· verificate in totale', tot)
