#!/usr/bin/env python3
"""Unisce data/players.json, data/coaches.json, data/seasons/*.json e i fatti verificati di data/facts.json
in data/bfc-data.js (letto da index.html).

Uso:  python3 tools/build_data.py
Eseguirlo dopo ogni modifica ai file in data/.
"""
import json, glob, os, datetime as dt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
players = json.load(open(os.path.join(root, 'data', 'players.json'), encoding='utf-8'))
coaches = json.load(open(os.path.join(root, 'data', 'coaches.json'), encoding='utf-8'))
# alla pagina arrivano solo i fatti verificati; gli altri restano in facts.json
all_facts = json.load(open(os.path.join(root, 'data', 'facts.json'), encoding='utf-8'))
facts = sorted((f for f in all_facts if f.get('status') == 'verificato'), key=lambda f: (f['date'], f['id']))
matches, seasons = [], []
for fn in sorted(glob.glob(os.path.join(root, 'data', 'seasons', '*.json'))):
    s = json.load(open(fn, encoding='utf-8'))
    seasons.append(s['season'])
    matches += s['matches']
matches.sort(key=lambda m: (m['date'], m['id']))
out = {'meta': {'seasons': seasons, 'built': dt.date.today().isoformat(), 'schema': 1},
       'players': players, 'coaches': coaches, 'matches': matches, 'facts': facts}
path = os.path.join(root, 'data', 'bfc-data.js')
with open(path, 'w', encoding='utf-8') as f:
    f.write('window.BFC_DATA = ')
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    f.write(';\n')
print(f'{path}: {len(players)} giocatori, {len(matches)} partite, {len(facts)} fatti verificati su {len(all_facts)}, stagioni {", ".join(seasons)}')
