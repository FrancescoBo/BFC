#!/usr/bin/env python3
"""Controlli di coerenza sui dati. Scrive data/qa/report.md, data/qa/minutes_diff.csv e data/qa/copertura-fatti.md.

Uso:  python3 tools/check_data.py            (esce con codice 1 se ci sono ERRORI)

Cosa controlla per ogni partita con status "enriched":
  - 11 titolari; ogni giocatore con minuti > 0 compare tra titolari o subentrati
  - il punteggio dei 90' / supplementari coincide con i gol negli eventi
  - i minuti ricostruiti da formazioni/cambi/rossi coincidono con "mins" (file Excel);
    le differenze NON correggono "mins": finiscono in minutes_diff.csv
Per le partite "seed" segnala solo cosa manca.

Controlla anche data/facts.json (regole in SCHEMA.md); errori e avvisi sui fatti sono contati a parte da quelli sulle partite.
"""
import json, glob, os, csv, sys, re, calendar, datetime as dt
from collections import Counter, defaultdict
from urllib.parse import urlparse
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

# ---------- fatti (data/facts.json) ----------
F_PRECISION = {'giorno': 10, 'mese': 7, 'anno': 4}  # lunghezza di "date" per ogni precisione
F_VALUES = {
    'precision': set(F_PRECISION),
    'date_type': {'annuncio', 'firma', 'ufficialita', 'presentazione', 'arrivo', 'decisione', 'evento', 'nascita', 'morte'},
    'category': {'mercato', 'societa', 'allenatori', 'persone', 'stadio', 'maglia', 'nazionale', 'tifo'},
    'relevance': {1, 2, 3},
    'status': {'da_verificare', 'verificato', 'discordante'},
}
F_FIELDS = ('id', 'date', 'precision', 'date_type', 'season', 'category', 'title', 'text', 'players', 'coaches', 'others',
            'relevance', 'status', 'sources', 'notes', 'collected', 'checked')
F_SOURCES = {'giornale_epoca', 'sito_ufficiale', 'stampa', 'libro', 'enciclopedia', 'database', 'altro'}
F_NO_URL = {'libro', 'giornale_epoca'}            # tipi di fonte che possono non avere un link
F_STRONG = {'giornale_epoca', 'sito_ufficiale'}   # ne basta una per un fatto verificato
F_TITLE_MAX, F_TEXT_MAX = 80, 500
MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']

def is_text(v): return isinstance(v, str) and bool(v.strip())

def valid_date(v, lengths=(4, 7, 10)):
    """AAAA, AAAA-MM o AAAA-MM-GG (solo le lunghezze ammesse) ed esistente nel calendario."""
    if not isinstance(v, str) or len(v) not in lengths or not re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?', v): return False
    try: dt.date.fromisoformat(v + '-01-01'[len(v) - 4:])
    except ValueError: return False
    return True

def season_name(y): return f'{y}/{(y + 1) % 100:02d}'

def late_seasons():
    """Stagioni ancora in corso dopo il 1° luglio: {anno: ultima partita giocata prima che inizi la stagione successiva}."""
    by = defaultdict(list)
    for m in matches: by[int(m['season'][:4])].append(m['date'])
    res = {}
    for y, ds in by.items():
        start = min(by[y + 1]) if y + 1 in by else '9999'
        last = max((d for d in ds if d < start), default='')
        if f'{y + 1}-07-01' <= last < f'{y + 2}-07-01': res[y + 1] = last
    return res
LATE = late_seasons()

def allowed_seasons(date):
    """Dal 1° luglio comincia la stagione nuova; se la vecchia era ancora in corso valgono tutte e due."""
    if len(date) == 4: return [None]
    y, mth = int(date[:4]), int(date[5:7])
    if mth < 7: return [season_name(y - 1)]
    res = [season_name(y)]
    if date <= LATE.get(y, '')[:len(date)]: res.append(season_name(y - 1))
    return res

def source_key(s):
    """Identità di una fonte: il dominio (senza sottodomini) oppure, se non c'è link, il nome."""
    host = (urlparse(s['url']).hostname or '') if is_text(s.get('url')) else ''
    if not host: return 'nome:' + ' '.join(str(s.get('name')).lower().split())
    p = host.split('.')
    return '.'.join(p[-3:] if len(p) > 2 and len(p[-1]) == 2 and p[-2] in ('co', 'com', 'org', 'net', 'gov', 'ac') else p[-2:])

def check_facts(facts):
    errs, wrn, seen, people = [], [], set(), defaultdict(list)
    today = dt.date.today().isoformat()
    if not isinstance(facts, list): return ['facts.json: deve essere una lista'], wrn
    for i, f in enumerate(facts):
        if not isinstance(f, dict): errs.append(f'fatto n. {i + 1}: non è un oggetto'); continue
        fid = f['id'] if is_text(f.get('id')) else f'fatto n. {i + 1}'
        def err(t): errs.append(f'{fid}: {t}')
        def warn(t): wrn.append(f'{fid}: {t}')
        for k in F_FIELDS:
            if k not in f: err(f'campo "{k}" mancante')
        for k in sorted(set(f) - set(F_FIELDS)): err(f'campo "{k}" non previsto')
        for k in ('id', 'title', 'text'):
            if k in f and not is_text(f[k]): err(f'"{k}" vuoto')
        if 'notes' in f and not isinstance(f['notes'], str): err('"notes" deve essere un testo (anche vuoto)')
        for k, ok in F_VALUES.items():
            v = f.get(k)
            if k in f and (isinstance(v, (bool, float, list, dict)) or v not in ok): err(f'"{k}" fuori elenco: {v!r}')
        # id: la data nell'id non si confronta con "date", perché l'id non cambia se la data viene corretta
        if is_text(f.get('id')):
            if not re.fullmatch(r'\d{4}(-\d{2}){0,2}(-[a-z0-9]+)+', f['id']): err('id non valido (serve data-descrizione-breve, minuscolo e senza accenti)')
            if f['id'] in seen: err('id duplicato')
            seen.add(f['id'])
        # date e stagione
        date, prec = f.get('date'), f.get('precision')
        date_ok = valid_date(date)
        if 'date' in f and not date_ok: err(f'data impossibile: {date!r}')
        if date_ok:
            if isinstance(prec, str) and prec in F_PRECISION and len(date) != F_PRECISION[prec]: err(f'data {date} non coerente con precision "{prec}"')
            if date > today[:len(date)]: err(f'data futura: {date}')
            ok = allowed_seasons(date)
            if 'season' in f and f['season'] not in ok: err(f'season {f["season"]!r} non coerente con {date} (attesa {" o ".join(x or "null" for x in ok)})')
        for k in ('collected', 'checked'):
            if f.get(k) is None:
                if k == 'collected' and k in f: err('"collected" vuoto')
            elif not valid_date(f[k], (10,)) or f[k] > today: err(f'"{k}" non valido o futuro: {f[k]!r}')
        if f.get('status') == 'da_verificare' and f.get('checked'): warn('"checked" compilato ma stato "da_verificare"')
        # persone
        who = set()
        for k, reg in (('players', players), ('coaches', coaches)):
            v = f.get(k, [])
            if not isinstance(v, list): err(f'"{k}" deve essere una lista'); continue
            for x in v:
                if not isinstance(x, str) or x not in reg: err(f'id inesistente in "{k}": {x!r}')
                else: who.add(x)
        v = f.get('others', [])
        if not isinstance(v, list): err('"others" deve essere una lista'); v = []
        for x in v:
            if not isinstance(x, dict) or set(x) != {'name', 'role'} or not is_text(x['name']) or not is_text(x['role']): err(f'"others": serve {{"name", "role"}}, trovato {x!r}')
            else: who.add(' '.join(x['name'].split()))
        if date_ok:
            for x in who: people[(date, x)].append(fid)
        # fonti
        src = f.get('sources', [])
        if not isinstance(src, list): err('"sources" deve essere una lista'); src = []
        elif not src and 'sources' in f: err('nessuna fonte')
        good = []
        for n, s in enumerate(src, 1):
            if not isinstance(s, dict): err(f'fonte {n}: non è un oggetto'); continue
            for k in ('name', 'supports'):
                if not is_text(s.get(k)): err(f'fonte {n}: "{k}" mancante')
            for k in sorted(set(s) - {'name', 'url', 'type', 'published', 'date', 'supports'}): err(f'fonte {n}: campo "{k}" non previsto')
            typ = s.get('type') if isinstance(s.get('type'), str) else None
            if typ not in F_SOURCES: err(f'fonte {n}: "type" fuori elenco: {s.get("type")!r}')
            url = s.get('url')
            if url:
                if not isinstance(url, str) or not re.match(r'https?://[^/\s]+\.[^/\s]+', url): err(f'fonte {n}: "url" non valido: {url!r}'); continue
            elif typ not in F_NO_URL: err(f'fonte {n}: "url" mancante (facoltativo solo per {" e ".join(sorted(F_NO_URL))})')
            elif typ == 'giornale_epoca' and not s.get('published'): warn(f'fonte {n}: giornale senza link e senza "published", non è rintracciabile')
            if s.get('published') and (not valid_date(s['published']) or s['published'] > today[:len(s['published'])]): err(f'fonte {n}: "published" non valido o futuro: {s["published"]!r}')
            sd = s.get('date')
            if sd:
                if not valid_date(sd): err(f'fonte {n}: "date" impossibile: {sd!r}')
                elif date_ok and f.get('status') == 'verificato' and not (sd.startswith(date) or date.startswith(sd)): warn(f'verificato, ma la fonte {n} indica un\'altra data ({sd})')
            good.append(s)
        if f.get('status') == 'verificato':
            if not f.get('checked'): err('verificato senza "checked"')
            if not any(s.get('type') in F_STRONG for s in good) and len({source_key(s) for s in good}) < 2:
                err('verificato senza fonti sufficienti (serve un giornale d\'epoca o un sito ufficiale, oppure due fonti diverse)')
            if src and not any(isinstance(s, dict) and s.get('url') for s in src): warn('verificato, ma nessuna fonte ha un link')
        # lunghezze
        if is_text(f.get('title')) and len(f['title']) > F_TITLE_MAX: warn(f'titolo di {len(f["title"])} caratteri (massimo {F_TITLE_MAX})')
        if is_text(f.get('text')) and len(f['text']) > F_TEXT_MAX: warn(f'testo di {len(f["text"])} caratteri (massimo {F_TEXT_MAX})')
    for (date, x), ids in sorted(people.items()):
        if len(ids) > 1: wrn.append(f'{" e ".join(ids)}: stessa data ({date}) e stessa persona ({x}), possibile doppione')
    return errs, wrn

def is_win(m):
    """Vittoria come nelle statistiche della dashboard: se si va oltre i 90' (supplementari o rigori) è un pareggio."""
    sc = m['score']
    if sc.get('pens') or 'dcr' in (m.get('excel_score') or ''): return False
    fin = sc.get('aet') or sc.get('ft')
    if not fin or (sc.get('aet') and sc.get('ft') and sc['ft'][0] == sc['ft'][1]): return False
    return fin[0] > fin[1] if m['home'].strip() == 'Bologna' else fin[1] > fin[0]

def write_coverage(facts):
    games = Counter(m['date'][5:] for m in matches)
    wins = Counter(m['date'][5:] for m in matches if is_win(m))
    done = Counter(f['date'][5:] for f in facts if f.get('status') == 'verificato' and f.get('precision') == 'giorno' and valid_date(f.get('date'), (10,)))
    days = [f'{m:02d}-{d:02d}' for m in range(1, 13) for d in range(1, calendar.monthrange(2024, m)[1] + 1)]  # 2024: c'è anche il 29 febbraio
    summer = [d for d in days if '07-01' <= d <= '08-20']
    todo = [d for d in summer if not done[d]]
    st = Counter(f.get('status') for f in facts)
    day = lambda d: f'{int(d[3:])} {MESI[int(d[:2]) - 1]}'
    with open(os.path.join(root, 'data/qa/copertura-fatti.md'), 'w', encoding='utf-8') as f:
        f.write('# Copertura dei fatti, giorno per giorno\n\nGenerato da `tools/check_data.py`: non modificare a mano. «Fatti» conta solo quelli `verificato` con giorno certo; «vittorie» segue le statistiche della dashboard (supplementari e rigori valgono come pareggio).\n\n')
        f.write(f'- fatti in archivio: {len(facts)} (verificati {st["verificato"]}, da verificare {st["da_verificare"]}, discordanti {st["discordante"]})\n')
        f.write(f'- giorni dell\'anno con almeno un fatto: {sum(1 for d in days if done[d])} su {len(days)}\n- giorni senza partite né fatti: {sum(1 for d in days if not games[d] and not done[d])}\n\n')
        f.write(f'## Dal 1° luglio al 20 agosto: {len(todo)} giorni su {len(summer)} ancora senza fatti\n\n')
        for title, l in (('Senza fatti e senza partite', [d for d in todo if not games[d]]), ('Senza fatti, ma con almeno una partita', [d for d in todo if games[d]])):
            f.write(f'**{title} ({len(l)}):** ' + (', '.join(day(d) + (f' ({games[d]})' if games[d] else '') for d in l) or 'nessuno') + '\n\n')
        f.write('Tra parentesi il numero di partite giocate in quel giorno.\n')
        for m in range(1, 13):
            f.write(f'\n## {MESI[m - 1].capitalize()}\n\n| giorno | partite | vittorie | fatti |\n|---|---:|---:|---:|\n')
            for d in days:
                if d[:2] == f'{m:02d}': f.write(f'| {day(d)} | {games[d]} | {wins[d]} | {done[d]} |\n')

facts = json.load(open(os.path.join(root, 'data/facts.json'), encoding='utf-8'))
f_errors, f_warns = check_facts(facts)

os.makedirs(os.path.join(root, 'data/qa'), exist_ok=True)
write_coverage([f for f in facts if isinstance(f, dict)] if isinstance(facts, list) else [])
with open(os.path.join(root, 'data/qa/minutes_diff.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['match', 'player', 'minuti_excel', 'minuti_ricostruiti', 'diff']); w.writerows(diffs)
with open(os.path.join(root, 'data/qa/report.md'), 'w', encoding='utf-8') as f:
    # i fatti stanno in cima: in fondo si perderebbero tra le migliaia di avvisi sulle partite
    f.write(f'# Report controlli\n\n## Fatti\n\n- fatti: {len(facts)}\n- errori: {len(f_errors)}\n- avvisi: {len(f_warns)}\n- copertura dell\'anno: vedi copertura-fatti.md\n\n')
    f.write('### Errori sui fatti\n' + (''.join(f'- {e}\n' for e in f_errors) or 'Nessuno.\n') + '\n### Avvisi sui fatti\n' + (''.join(f'- {w}\n' for w in f_warns) or 'Nessuno.\n'))
    f.write(f'\n## Partite\n\n- partite: {len(matches)} (arricchite: {n_enr}, solo seed: {n_seed})\n- errori: {len(errors)}\n- avvisi: {len(warns)}\n- differenze di minuti Excel vs ricostruiti: {len(diffs)} (vedi minutes_diff.csv)\n\n')
    f.write('### Errori sulle partite\n' + ''.join(f'- {e}\n' for e in errors) + '\n### Avvisi sulle partite\n' + ''.join(f'- {w}\n' for w in warns))
print(f'FATTI: {len(facts)} · errori {len(f_errors)} · avvisi {len(f_warns)}')
for e in f_errors[:25]: print('  ERRORE', e)
for w in f_warns[:25]: print('  AVVISO', w)
if max(len(f_errors), len(f_warns)) > 25: print('  … elenco completo in data/qa/report.md')
print(f'PARTITE: {len(matches)} (arricchite {n_enr}, seed {n_seed}) · errori {len(errors)} · avvisi {len(warns)} · diff minuti {len(diffs)}')
for e in errors[:25]: print('ERRORE', e)
sys.exit(1 if errors or f_errors else 0)
