# Prompt per Claude Sonnet: raccolta dati Bologna FC, stagioni 2024/25 e 2025/26

> Da incollare all'inizio di una sessione che abbia (1) accesso in scrittura al repository `FrancescoBo/BFC` e (2) **Claude in Chrome** attivo (serve un browser vero: diretta.it non si legge con WebFetch né con curl).

---

Lavori sul repository `FrancescoBo/BFC` (dashboard sui giocatori del Bologna FC). Scrivi in italiano. Il tuo compito: **completare con i dati partita per partita da diretta.it le 107 partite delle stagioni 2024/25 e 2025/26** già presenti come "seed", poi verificare che la dashboard funzioni. Lavora in autonomia fino alla fine; fermati solo nei casi indicati in "Quando fermarsi".

## 0. Prima di tutto

1. Leggi `README.md`, `SCHEMA.md`, `docs/esempio-partita.json` (una partita completa, **è il formato da imitare**), `tools/check_data.py`, `tools/build_data.py`.
2. Guarda `data/seasons/2024-25.json` e `2025-26.json` (partite `status: "seed"`) e `data/players.json`.
3. Lancia `python3 tools/check_data.py` e `python3 tools/build_data.py` per vedere lo stato di partenza (devono passare sul seed).
4. Carica gli strumenti di Chrome in **una sola** ToolSearch (`tabs_context_mcp`, `tabs_create_mcp`, `navigate`, `javascript_tool`, `get_page_text`, `tabs_close_mcp`), chiama `tabs_context_mcp`, e lavora in una **nuova scheda**. Niente screenshot: estrai i dati con JavaScript in blocco.

## 1. Elenco delle partite su diretta.it

1. Apri `https://www.diretta.it/squadra/bologna/0M9xNN8N/risultati/`.
2. Accetta/rifiuta i cookie nel modo più restrittivo se compaiono.
3. Clicca "Mostra più incontri" (ogni clic aggiunge ~40 partite, amichevoli comprese) finché non compare la partita del 18/08/2024 o una precedente. Le partite sono righe `.event__match`.
4. Estrai per ogni riga: data, competizione/turno (intestazione `.event__title`), squadre, punteggio, id partita (`mid`, dal link). Tieni solo: Serie A, Coppa Italia, Supercoppa italiana, Champions League, Europa League.
5. **Abbina** ogni partita ai seed per **data + avversario** (i nomi possono differire leggermente: normalizza minuscole/accenti, tieni una tabella di sinonimi). Attesi: 51 (2024/25) + 56 (2025/26) = 107. Scrivi in `data/qa/abbinamento.md` ciò che non combacia e **non forzare**.
6. Salva l'id partita nel campo `diretta` del seed. L'id partita è il parametro `mid` nell'URL (es. `Ek6gQZI5`).

## 2. Per ogni partita

Apri la pagina della partita (URL `https://www.diretta.it/partita/<slug>/<id>/riassunto/` o quella che si ottiene dal link in elenco; usa quella già presente per l'esempio) e, con `javascript_tool`, estrai:

**Scheda "Sintesi"** (eventi): righe `.smv__incident`
- minuto: `.smv__timeBox` (aria-label tipo "Minuto 9'"; per `90+3'` salva `min: 90, extra: 3`);
- tipo dall'icona `svg[data-icon]`: `incidents_yellow-card`, `incidents_red-card`, `incidents_substitution`, e le icone di gol / rigore / autogol / doppia ammonizione. **I nomi esatti di queste ultime non sono ancora catalogati: la prima volta che li incontri, scrivili in `docs/icone-diretta.md`** (nome dell'icona → significato → esempio di partita) e usa quel file per le partite successive;
- giocatori: `a.smv__playerName` (href `/giocatore/slug/ID/`); in una sostituzione il **primo** nome è chi **entra**;
- dettagli: `.smv__subIncident` ("(Rigore)", nome dell'assist, motivo del cartellino);
- punteggi parziali: righe "1 TEMPO", "2 TEMPO" e, se ci sono, supplementari e rigori. Il risultato a 90′ (`ft`) = somma dei gol di 1° + 2° tempo.

**Scheda "Formazioni"** (`.../riassunto/formazioni/?mid=<id>`): si carica a richiesta, scorri la pagina e aspetta ~4 secondi. Da qui prendi i titolari del Bologna (11) e la panchina (`bench`). Salva solo il Bologna in `lineups`; per gli avversari non servono formazioni.

Compila la partita seguendo `docs/esempio-partita.json`:
- `score`: `ft` ai 90′; `aet` dopo i supplementari (cumulativo, comprende i 90′); `pens` = solo la serie dei rigori. **Attenzione:** diretta.it e il file Excel mostrano per le partite ai rigori un risultato che include i rigori (es. 7-6 = 2-2 + 5-4): non va salvato così, vedi SCHEMA.md.
- `events`: gol e cartellini di **entrambe** le squadre; per i giocatori del Bologna l'`id` del file `players.json`, per gli avversari `player: null` e solo `player_name`. Autogol: `kind: "own_goal"`, `team` = squadra di chi lo segna.
- `subs` e `lineups` solo per il Bologna.
- `status`: `"enriched"` solo se la partita supera `check_data.py`.
- **Non toccare mai** `mins`, `excel_score`, `id`, `round` (sono già nel seed).

**Giocatori:** associa l'ID diretta (`/giocatore/slug/ID/`) al giocatore in `players.json` compilando `diretta` con `slug/ID` e, se è mostrato, il ruolo (`role`: P/D/C/A). Se compare un giocatore del Bologna non presente in `players.json` (può succedere per chi non ha minuti ma è in panchina), **aggiungilo** con id slug `cognome-nome`, nazionalità/nascita `null` se non le trovi, e segnalalo in `data/qa/nuovi-giocatori.md`.

## 3. Controlli

Dopo ogni gruppo di partite lancia:
```
python3 tools/check_data.py
python3 tools/build_data.py
```
`check_data.py` ricostruisce i minuti da formazioni, cambi ed espulsioni con la convenzione diretta.it (titolare dal 1′, uscita inclusa: uscita − ingresso + 1) e li confronta con `mins`; controlla che i gol corrispondano al punteggio, che i titolari siano 11, ecc.

- Se una partita **non torna**, rileggi la pagina una volta (un evento mancante o un'icona nuova sono le cause più comuni). Se continua a non tornare, **non modificare i dati per far passare il controllo**: lascia `status: "seed"`, aggiungi una riga a `data/qa/da-verificare.md` (partita, che cosa non torna, cosa hai provato) e vai avanti.
- Differenze dei minuti: non vanno corrette in `mins`; finiscono in `data/qa/minutes_diff.csv`.

## 4. Commit

Un commit dopo ogni blocco **stagione + competizione** (es. "2025/26 Serie A: dati partita"), con `data/bfc-data.js` rigenerato. Fai push su `main`. Messaggi in italiano. Non committare `data/qa/` solo se vuoto.

## 5. Ritmo e buone maniere

- Estrai più dati per chiamata JavaScript (una funzione che restituisce un JSON completo per la partita), non un elemento alla volta.
- Pausa di 2–3 secondi tra una pagina e l'altra. Non aprire più di una scheda per volta; chiudi le schede che hai creato alla fine.
- Non ripetere all'infinito: **dopo 2–3 tentativi falliti sulla stessa azione, fermati e chiedi** (vedi sotto).
- Non inventare nulla: se un dato non c'è, `null` e una riga in `data/qa/`.

## 6. Quando fermarsi e chiedere

- L'estensione Chrome non risponde, o diretta.it mostra un blocco/CAPTCHA (non aggirarlo).
- La struttura delle pagine è cambiata rispetto a quanto descritto e non riesci a ricavare gli eventi in 2–3 tentativi.
- Più del 10% delle partite di un blocco non torna con `check_data.py`.
- Il push su GitHub viene rifiutato.

## 7. Alla fine

1. Apri `index.html` (con `python3 -m http.server` e Chrome, oppure guarda i dati con uno script) e verifica: nessun errore in console; nella Panoramica 107 partite; V–N–P e gol coerenti con il file Excel; presenze per giocatore coerenti con `Foglio2` dell'Excel.
2. Scrivi un **rapporto finale** (nel messaggio, e in `data/qa/report.md` generato dal check) con: partite arricchite / rimaste seed (e perché), anomalie, nuove icone catalogate, nuovi giocatori, tempo/errori incontrati, e **come vedresti l'estensione ad altre stagioni** (cosa ha richiesto più lavoro, cosa si può automatizzare).
