# Bologna FC · Giocatori nella storia

Dashboard a schede sui giocatori del Bologna: presenze, minuti, titolare/subentrato, gol, assist e cartellini, per competizione e stagione.
È una pagina statica (`index.html`) che legge `data/bfc-data.js`: nessun server, si pubblica con GitHub Pages.

**Stato attuale:** (formazioni e cambi delle coppe 1960/61-1973/74 da Transfermarkt, vedi data/qa/da-verificare.md) stagioni 1945/46 (Divisione Nazionale Alta Italia e Coppa Alta Italia), 1946/47 (Serie A), 1947/48 (Serie A), 1948/49 (Serie A), 1949/50 (Serie A), 1950/51 (Serie A), 1951/52 (Serie A), 1952/53 (Serie A), 1953/54 (Serie A), 1954/55 (Serie A e Coppa Mitropa), 1955/56 (Serie A), 1956/57 (Serie A), 1957/58 (Serie A e Coppa Italia), 1958/59 (Serie A e Coppa Italia), 1959/60 (Serie A, Coppa Italia e Coppa Mitropa 1960), 1960/61 (Serie A, Coppa Italia e Coppa Mitropa 1961), 1961/62 (Serie A, Coppa Italia e Coppa Mitropa 1962), 1962/63 (Serie A, Coppa Italia e Coppa Mitropa), 1963/64 (Serie A con spareggio scudetto, Coppa Italia e Coppa Mitropa), 1964/65 (Serie A, Coppa Italia e Coppa dei Campioni), 1965/66 (Serie A e Coppa Italia), 1966/67 (Serie A, Coppa Italia e Coppa delle Fiere), 1967/68 (Serie A, Coppa Italia e Coppa delle Fiere), 1968/69 (Serie A, Coppa Italia, Coppa delle Fiere e Coppa delle Alpi), 1969/70 (Serie A e Coppa Italia), 1970/71 (Serie A, Coppa Italia, Coppa delle Coppe, Coppa di Lega Italo-Inglese e Coppa Anglo-Italiana), 1971/72 (Serie A, Coppa Italia e Coppa UEFA), stagioni 1972/73 (Serie A, Coppa Italia, Coppa Mitropa e Coppa Anglo-Italiana), stagioni 1973/74 (Serie A e Coppa Italia, vinta), stagioni 1974/75 (Serie A, Coppa Italia e Coppa delle Coppe), stagioni 1975/76 (Serie A e Coppa Italia), stagioni 1976/77 (Serie A e Coppa Italia), stagioni 1977/78 (Serie A e Coppa Italia), stagioni 1978/79 (Serie A e Coppa Italia), stagioni 1979/80 (Serie A e Coppa Italia), stagioni 1980/81 (Serie A e Coppa Italia), stagioni 1981/82 (Serie A e Coppa Italia), stagioni 1982/83 (Serie B e Coppa Italia), stagioni 1983/84 (Serie C1, Coppa Italia e Coppa Italia Serie C), stagioni 1984/85 (Serie B e Coppa Italia), stagioni 1985/86 (Serie B e Coppa Italia), stagioni 1986/87 (Serie B e Coppa Italia), stagioni 1987/88 (Serie B e Coppa Italia), stagioni 1988/89 (Serie A, Coppa Italia e Coppa Mitropa), 1989/90 (Serie A e Coppa Italia), 1990/91 (Serie A, Coppa Italia e Coppa UEFA), 1991/92 (Serie B e Coppa Italia), 1992/93 (Serie B e Coppa Italia), 1993/94 (Serie C1 con play-off, Coppa Italia e Coppa Italia Serie C), 1994/95 (Serie C1, Coppa Italia e Coppa Italia Serie C), 1995/96 (Serie B e Coppa Italia), 1996/97 (Serie A e Coppa Italia), 1997/98 (Serie A e Coppa Italia), 1998/99 (Serie A, con Coppa UEFA, Coppa Intertoto e spareggio UEFA), 1999/00 (Serie A, con la Coppa UEFA), 2000/01 (Serie A), 2001/02 (Serie A), 2002/03 (Serie A, con la Coppa Intertoto), 2003/04 (Serie A), 2004/05 (Serie A, con lo spareggio salvezza), 2005/06 (Serie B), 2006/07 (Serie B), 2007/08 (Serie B), 2008/09, 2009/10, 2010/11, 2011/12, 2012/13, 2013/14, 2014/15 (Serie B), 2015/16, 2016/17, 2017/18, 2018/19, 2019/20, 2020/21, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26 e 2026/27 fino alla 14ª giornata (1373 partite, 512 giocatori). I minuti e i risultati arrivano dal file Excel di partenza;
formazioni, cambi, gol e cartellini si raccolgono partita per partita da diretta.it (vedi `prompts/`).

## Struttura

```
index.html               la dashboard (HTML + JS, nessuna dipendenza)
  seasons/2009-10.json
  seasons/2010-11.json
  seasons/2011-12.json
  seasons/2012-13.json
  seasons/2013-14.json
  seasons/2014-15.json
  seasons/2015-16.json
  seasons/2016-17.json
  seasons/2017-18.json
  seasons/2018-19.json
  seasons/2019-20.json
  seasons/2020-21.json
data/
  players.json           anagrafica giocatori (id, cognome, nome, nazionalità, nascita, id diretta.it, ruolo)
  seasons/2021-22.json
  seasons/2022-23.json
  seasons/2023-24.json
  seasons/2024-25.json   una file per stagione: partite con minuti, formazioni, cambi, eventi
  seasons/2025-26.json
  seasons/2026-27.json
  facts.json             fatti fuori dalle partite (mercato, società, stadio, maglia…), con fonti e stato di verifica
  bfc-data.js            GENERATO da tools/build_data.py (è quello che legge la pagina)
  qa/                    report dei controlli (report.md, minutes_diff.csv, copertura-fatti.md) e note sui dubbi
tools/
  build_data.py          unisce players.json, coaches.json, seasons/*.json e i fatti verificati in data/bfc-data.js
  check_data.py          controlli di coerenza (punteggi vs gol, minuti vs formazioni, ecc.) e sui fatti
docs/esempio-partita.json  una partita completa, come riferimento del formato
prompts/                 prompt per Claude (Sonnet) per raccogliere i dati
SCHEMA.md                descrizione di tutti i campi e delle convenzioni
```

## Uso

```bash
python3 tools/check_data.py    # controlli (scrive data/qa/report.md e data/qa/copertura-fatti.md)
python3 tools/build_data.py    # rigenera data/bfc-data.js
# poi apri index.html nel browser (doppio clic, oppure: python3 -m http.server)
```

Dopo ogni modifica ai file in `data/` bisogna rieseguire `build_data.py` e fare il commit anche di `data/bfc-data.js`.

## Pubblicazione

GitHub → Settings → Pages → Source: *Deploy from a branch* → branch `main`, cartella `/ (root)`.

## Stato di una partita

- `seed`: ci sono solo i dati del file Excel (minuti, risultato così com'era nel file).
- `enriched`: formazioni, cambi ed eventi raccolti da diretta.it e superati i controlli.

La dashboard funziona con partite in entrambi gli stati e dichiara quante partite hanno gli eventi.

## Fatti

`data/facts.json` raccoglie i fatti legati al Bologna ma non alle partite. Il formato è in `SCHEMA.md`.

- Un fatto nuovo entra come `da_verificare` e passa a `verificato` solo con fonti sufficienti: un giornale d'epoca o un sito ufficiale, oppure due fonti diverse. Se le fonti non concordano è `discordante`.
- Nella scheda «Fatti» arrivano solo i `verificato`. Gli altri restano in `facts.json`, che è comunque pubblico come il resto del repository.
- `data/qa/copertura-fatti.md` conta partite, vittorie e fatti per ogni giorno dell'anno; in cima ci sono i giorni tra il 1° luglio e il 20 agosto ancora senza fatti.
- Le nascite non vanno in `facts.json`: la scheda le ricava da `players.json` e `coaches.json`. Le soglie sono `BIRTH_MIN_PRES` (100 presenze) e `BIRTH_MIN_BENCH` (30 panchine) in `index.html`.
- La barra in alto con stagione e competizione non compare in questa scheda, perché filtra le partite. La scelta fatta resta valida quando si torna alle altre schede.

## Convenzioni principali (dettagli in SCHEMA.md)

- **Minuti** come su diretta.it: titolare dal 1′, subentrato dal minuto d'ingresso, entrambi fino al minuto di uscita incluso (uscita − ingresso + 1).
- **Risultato** in tre parti: 90′, dopo i supplementari (cumulativo), rigori (solo la serie dal dischetto). Ai rigori = pareggio nelle statistiche.
- **Competizione e turno** sono campi separati; le schede aggregate usano solo la competizione.
