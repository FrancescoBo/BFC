#!/usr/bin/env python3
"""Controlli di coerenza sui dati. Scrive data/qa/report.md e data/qa/minutes_diff.csv.

Uso:  python3 tools/check_data.py            (esce con codice 1 se ci sono ERRORI)

Cosa controlla per ogni partita con status "enriched":
  - 11 titolari; ogni giocatore con minuti > 0 compare tra titolari o subentrati
  - il punteggio dei 90' / supplementari coincide con i gol negli eventi
  - i minuti ricostruiti da formazioni/cambi/rossi coincidono con "mins" (file Excel);
    le differenze NON correggono "mins": finiscono in minutes_diff.csv
Per le partite "seed" segnala solo cosa manca.
"""
import json, glob, os, csv, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
players = {p['id']: p for p in json.load(open(os.path.join(root, 'data/players.json'), encoding='utf-8'))}
matches = []
for fn in sorted(glob.glob(os.path.join(root, 'data/seasons/*.json'))):
    matches += json.load(open(fn, encoding='utf-8'))['matches']
coaches = {c['id']: c for c in json.load(open(os.path.join(root, 'data/coaches.json'), encoding='utf-8'))}
TITOLARI_INCOMPLETI = {'1988-12-08-banik-ostrava-coppa-mitropa', '1993-10-30-empoli-serie-c1'}
errors, warns, diffs = [], [], []
n_seed = n_enr = 0
ids_seen = set()

# gare sospese: minuto a cui si sono interrotte (vale per il minutaggio)
SOSPESE = {'1999-10-12-sampdoria-coppa-italia': 50}

def end_minute(m):
    if m['id'] in SOSPESE: return SOSPESE[m['id']]
    return 120 if m['score'].get('aet') else 90

def rebuild_minutes(m):
    """Convenzione del file Excel / diretta.it: titolare dal 1', subentrato dal minuto d'ingresso,
    entrambi contati fino al minuto di uscita INCLUSO: minuti = uscita - ingresso + 1."""
    end = end_minute(m)
    lu = m.get('lineups', {})
    inn = {p: 1 for p in lu.get('starters', [])}
    out = {}
    for s in m.get('subs', []):
        out[s['out']] = s['min']
        inn[s['in']] = s['min']
    for e in m.get('events', []):
        if e['type'] == 'card' and e['card'] in ('red', 'second_yellow') and e['team'] == 'BOL' and e.get('player') and e['min'] is not None:
            out.setdefault(e['player'], e['min'])
    res = {}
    for p, i in inn.items():
        o = out.get(p, end)
        res[p] = max(0, o - i + 1)
    return res

for m in matches:
    mid = m['id']
    if mid in ids_seen: errors.append(f'{mid}: id duplicato')
    ids_seen.add(mid)
    # prima del 1920 il Bologna non aveva un allenatore
    if m.get('coach') not in coaches and not (m.get('coach') is None and m.get('season') in ('1909/10', '1910/11', '1911/12', '1912/13', '1913/14', '1914/15', '1919/20')): errors.append(f'{mid}: allenatore mancante o sconosciuto ({m.get("coach")})')
    if not isinstance(m.get('num'), int) and m.get('competition') != 'Campionato Alta Italia' and (m.get('season'), m.get('competition')) != ('1926/27', 'Coppa Italia'): errors.append(f'{mid}: num (numero progressivo) mancante')
    if not str(m.get('city') or '').strip(): errors.append(f'{mid}: city mancante')
    so = m.get('shootout')
    if so is not None or m['score'].get('pens'):
        if not so and m.get('shootout_unknown'): pass
        elif not so: errors.append(f'{mid}: ci sono i rigori ma manca "shootout"')
        else:
            bh = m['home'].strip() == 'Bologna'
            nb = sum(1 for k in so if k['team'] == 'BOL' and k['scored']); no = sum(1 for k in so if k['team'] == 'OPP' and k['scored'])
            if m['score'].get('pens') != ([nb, no] if bh else [no, nb]): errors.append(f'{mid}: rigori segnati {nb}-{no} (Bologna-avversario) ≠ score.pens {m["score"].get("pens")}')
    for p in m['mins']:
        if p not in players: errors.append(f'{mid}: giocatore sconosciuto in mins: {p}')
    if m['status'] == 'seed':
        n_seed += 1
        continue
    n_enr += 1
    sc = m['score']
    if not sc.get('ft'): errors.append(f'{mid}: score.ft mancante')
    if not m.get('diretta'): warns.append(f'{mid}: id diretta mancante')
    lu = m.get('lineups') or {}
    if mid in TITOLARI_INCOMPLETI and len(lu.get('starters', [])) == 10: warns.append(f'{mid}: titolari = 10 (11° non riportato da Transfermarkt, noto)')
    elif len(lu.get('starters', [])) != 11: errors.append(f'{mid}: titolari = {len(lu.get("starters", []))} (attesi 11)')
    known = set(lu.get('starters', [])) | {s['in'] for s in m.get('subs', [])}
    for p, v in m['mins'].items():
        if v > 0 and p not in known: errors.append(f'{mid}: {p} ha minuti ma non è né titolare né subentrato')
    for p in known:
        if p not in players: errors.append(f'{mid}: giocatore sconosciuto in formazioni/cambi: {p}')
        elif m['mins'].get(p, 0) == 0: warns.append(f'{mid}: {p} in formazione/cambi ma 0 minuti in "mins"')
    # gol vs punteggio
    ev = m.get('events')
    for e in (ev or []):
        if e.get('min') is None and not (e['type'] == 'card' and e['card'] in ('yellow', 'second_yellow', 'red')) and not (e['type'] == 'goal' and m.get('goal_minutes_unknown')): errors.append(f'{mid}: minuto mancante in evento {e["type"]} (ammesso solo per i cartellini)')
    if ev is None:
        errors.append(f'{mid}: events mancante')
    elif m.get('awarded'):
        pass  # risultato a tavolino: i gol non corrispondono al punteggio
    else:
        bol_home = m['home'].strip() == 'Bologna'
        def goals(max_min=None, min_min=None):
            b = o = 0
            for e in ev:
                if e['type'] != 'goal': continue
                if max_min is not None and e['min'] is not None and e['min'] > max_min: continue
                if min_min is not None and e['min'] is not None and e['min'] < min_min: continue
                own = e.get('kind') == 'own_goal'
                bol = (e['team'] == 'BOL') != own
                b += bol; o += (not bol)
            return b, o
        b90, o90 = goals(max_min=90)
        exp = (sc['ft'][0], sc['ft'][1]) if sc.get('ft') else None
        if exp and not m.get('goals_unknown'):
            eb, eo = (exp[0], exp[1]) if bol_home else (exp[1], exp[0])
            if (b90, o90) != (eb, eo): errors.append(f'{mid}: gol nei 90\' {b90}-{o90} (Bologna-avversario) ≠ punteggio {eb}-{eo}')
        if sc.get('aet'):
            bt, ot = goals()
            ea, eo2 = (sc['aet'][0], sc['aet'][1]) if bol_home else (sc['aet'][1], sc['aet'][0])
            if (bt, ot) != (ea, eo2): errors.append(f'{mid}: gol totali {bt}-{ot} ≠ punteggio dopo supplementari {ea}-{eo2}')
    # minuti
    rb = rebuild_minutes(m)
    for p in sorted(set(rb) | set(m['mins'])):
        a, b = m['mins'].get(p, 0), rb.get(p, 0)
        if a != b: diffs.append([mid, p, a, b, b - a])

os.makedirs(os.path.join(root, 'data/qa'), exist_ok=True)
with open(os.path.join(root, 'data/qa/minutes_diff.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['match', 'player', 'minuti_excel', 'minuti_ricostruiti', 'diff']); w.writerows(diffs)
with open(os.path.join(root, 'data/qa/report.md'), 'w', encoding='utf-8') as f:
    f.write(f'# Report controlli\n\n- partite: {len(matches)} (arricchite: {n_enr}, solo seed: {n_seed})\n- errori: {len(errors)}\n- avvisi: {len(warns)}\n- differenze di minuti Excel vs ricostruiti: {len(diffs)} (vedi minutes_diff.csv)\n\n')
    f.write('## Errori\n' + ''.join(f'- {e}\n' for e in errors) + '\n## Avvisi\n' + ''.join(f'- {w}\n' for w in warns))
print(f'partite {len(matches)} (arricchite {n_enr}, seed {n_seed}) · errori {len(errors)} · avvisi {len(warns)} · diff minuti {len(diffs)}')
for e in errors[:25]: print('ERRORE', e)
sys.exit(1 if errors else 0)
