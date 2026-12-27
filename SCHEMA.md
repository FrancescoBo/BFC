# Schema dati (v1)

Tutti i file sono JSON in UTF-8. Gli identificativi dei giocatori sono slug (`cognome-nome` senza accenti, minuscolo) e sono la chiave in tutti i file.

## data/players.json

Lista di oggetti:

| campo | tipo | note |
|---|---|---|
| `id` | stringa | slug, univoco (`orsolini-riccardo`) |
| `surname`, `name` | stringa | `name` può essere vuoto (es. brasiliani con un solo nome) |
| `nationality` | stringa | in italiano, come nel file Excel |
| `birth` | `YYYY-MM-DD` | |
| `diretta` | stringa o null | parte finale del link diretta.it: `slug/ID`, da `/giocatore/slug/ID/` (es. `casale-nicolo/WAb3qgda`) |
| `role` | stringa o null | `P`, `D`, `C`, `A` (portiere, difensore, centrocampista, attaccante), da diretta.it |

## data/coaches.json

Lista di allenatori con gli stessi campi di `players.json` (senza `role`): `id` (slug), `surname`, `name`, `nationality`, `birth`, `diretta` (`slug/ID`). Ogni partita rimanda all'allenatore con il campo `coach`.

## data/facts.json

Lista dei fatti legati al Bologna ma non alle partite. Tutti i campi della tabella devono esserci sempre (liste vuote `[]`, testo vuoto `""` o `null` dove indicato) e non se ne possono aggiungere altri; `check_data.py` controlla queste regole.

| campo | tipo | note |
|---|---|---|
| `id` | stringa | `data-descrizione-breve`, minuscolo, senza accenti, univoco. Non cambia più, nemmeno se poi la data viene corretta |
| `date`, `precision` | stringa | `AAAA-MM-GG` con `giorno`, `AAAA-MM` con `mese`, `AAAA` con `anno`. Mai un giorno inventato |
| `date_type` | stringa | che cosa è successo in quella data: `annuncio`, `firma`, `ufficialita`, `presentazione`, `arrivo`, `decisione`, `evento`, `nascita`, `morte` |
| `season` | stringa o null | `1952/53`, vedi sotto; `null` se la data è solo un anno |
| `category` | stringa | `mercato`, `societa`, `allenatori`, `persone`, `stadio`, `maglia`, `nazionale`, `tifo` |
| `title`, `text` | stringa | titolo fino a 80 caratteri; testo di due o tre frasi scritte da noi, fino a 500 (oltre: avviso) |
| `players`, `coaches` | lista di id | id già presenti in `players.json` e `coaches.json` |
| `others` | lista di oggetti | chi non ha una scheda: `{ "name": "Nome Cognome", "role": "presidente" }`. Il nome va scritto sempre allo stesso modo, perché è la chiave del filtro per persona |
| `relevance` | intero | 1 = curiosità, 2 = buon post breve, 3 = può reggere un carosello |
| `status` | stringa | `da_verificare`, `verificato`, `discordante` |
| `sources` | lista | almeno una fonte, vedi sotto |
| `notes` | stringa | dubbi e appunti, anche vuota |
| `collected` | `AAAA-MM-GG` | giorno in cui il fatto è stato raccolto |
| `checked` | `AAAA-MM-GG` o null | giorno della verifica; `null` prima, obbligatorio se `verificato` |

**Stagione.** Dal 1° luglio comincia la stagione nuova. Se però la vecchia era ancora in corso (per esempio il 1924/25, finito il 23 agosto 1925, o il 2019/20, finito il 2 agosto 2020), fino alla sua ultima partita sono valide entrambe: si indica quella a cui il fatto si riferisce (un acquisto di luglio di solito riguarda la nuova). I periodi si ricavano dalle partite in archivio, non c'è una lista da aggiornare.

### Fonti (`sources`)

| campo | note |
|---|---|
| `name` | obbligatorio: nome della fonte |
| `url` | link `http(s)`, obbligatorio; facoltativo solo per `libro` e `giornale_epoca` |
| `type` | obbligatorio: `giornale_epoca`, `sito_ufficiale`, `stampa`, `libro`, `enciclopedia`, `database`, `altro` |
| `published` | facoltativo: data di pubblicazione (`AAAA`, `AAAA-MM` o `AAAA-MM-GG`). Da mettere sempre per un giornale senza link, altrimenti non si ritrova |
| `date` | facoltativo: la data **del fatto** secondo questa fonte. Serve soprattutto nei fatti `discordante` |
| `supports` | obbligatorio: che cosa conferma la fonte (es. «data dell'annuncio e cifra») |

Un fatto è `verificato` se ha almeno una fonte `giornale_epoca` o `sito_ufficiale`, oppure due fonti diverse. Due fonti sono diverse se cambia il dominio (`archivio.esempio.it` ed `esempio.it` contano come uno solo) o, quando manca il link, il nome.

Se nessuna fonte di un fatto `verificato` ha un link, il fatto è ammesso ma `check_data.py` lo segnala con un avviso.

Esempio completo (inventato, serve solo a mostrare il formato), con tutti i campi:

```json
{
  "id": "1952-07-10-esempio-di-fatto",
  "date": "1952-07-10",
  "precision": "giorno",
  "date_type": "annuncio",
  "season": "1952/53",
  "category": "mercato",
  "title": "Titolo breve, massimo 80 caratteri",
  "text": "Due o tre frasi scritte da noi.",
  "players": ["cognome-nome"],
  "coaches": ["cognome-nome"],
  "others": [
    { "name": "Nome Cognome", "role": "presidente" }
  ],
  "relevance": 2,
  "status": "verificato",
  "sources": [
    {
      "name": "Nome del giornale",
      "type": "giornale_epoca",
      "published": "1952-07-11",
      "date": "1952-07-10",
      "supports": "data dell'annuncio e cifra"
    },
    {
      "name": "Nome del sito",
      "url": "https://www.esempio.it/pagina",
      "type": "stampa",
      "published": "2012-07",
      "date": "1952-07",
      "supports": "nomi delle persone; per la data indica solo il mese"
    }
  ],
  "notes": "",
  "collected": "2026-12-27",
  "checked": "2026-12-27"
}
```

## data/seasons/AAAA-AA.json

`{ "season": "2025/26", "matches": [ ... ] }`

### Partita

| campo | tipo | note |
|---|---|---|
| `id` | stringa | `AAAA-MM-GG-avversario-competizione`, univoco; non cambia mai |
| `season` | stringa | `2025/26` |
| `competition` | stringa | `Serie A`, `Serie B`, `Serie C1` (1994/95, girone A), `Coppa Italia`, `Coppa Italia Serie C` (1994/95), `Supercoppa italiana`, `Champions League`, `Europa League`, `Coppa Intertoto` (1998/99, 2002/03), `Coppa UEFA` (1998/99, 1999/00) (altre da aggiungere) |
| `round` | oggetto | il **turno**, vedi sotto |
| `date` | `YYYY-MM-DD` | |
| `date_verified` | `true` se la data coincide in 3 fonti (poi non si ricontrolla, salvo nuove evidenze) | campo assente se non verificata; `tools/mark_dates.py` |
| `home`, `away` | stringa | nomi come nel file Excel (`Bologna` per il Bologna) |
| `num` | intero | numero progressivo della partita nella storia del club (da bolognafc.it/storia/rossoblu, stagioni 2024/25 = 3993…4099) |
| `city` | stringa | città in cui si è giocata, da bolognafc.it (es. `Roma` per Lazio–Bologna, `Riyadh` per la Supercoppa) |
| `country` | stringa, opzionale | solo se la città è fuori Italia: federazione calcistica (es. `Inghilterra` per Birmingham e Liverpool, non Regno Unito); la scheda Partite la mostra tra parentesi |
| `score` | oggetto | `{ "ft": [h,a] o null, "aet": [h,a] o null, "pens": [h,a] o null }` — vedi sotto |
| `excel_score` | stringa | risultato originale del file Excel, **non modificare** (tracciabilità) |
| `diretta` | stringa o null | id partita su diretta.it (parametro `mid`) |
| `status` | `seed` o `enriched` | |
| `mins` | oggetto | `{ idGiocatore: minuti }` dal file Excel, **non modificare**; solo giocatori con minuti > 0 |
| `lineups` | oggetto | solo se `enriched`: `{ "starters": [11 id], "bench": [id] }` (solo Bologna; `bench` = tutti i convocati in panchina) |
| `subs` | lista | solo Bologna: `{ "min": 46, "extra": null, "in": id, "out": id }` |
| `coach` | stringa | id dell'allenatore del Bologna (`data/coaches.json`); `coach_note` (facoltativo) segnala se su diretta.it in panchina risulta un altro (es. allenatore squalificato) |
| `shootout` | lista | solo se ci sono stati i rigori: tutti i tiri della serie, vedi sotto. **Non** fa parte di `events`: non conta nei gol delle statistiche |
| `events` | lista | gol e cartellini di entrambe le squadre, vedi sotto. Assente nelle partite `seed`, salvo i gol noti senza formazioni (Coppa Italia Serie C 1994/95) |

### Turno (`round`)

`{ "label": "Quarti di finale - Ritorno", "stage": "qf", "number": null, "leg": 2 }`

- `label`: testo mostrato.
- `label` dei turni di Coppa Italia: nome usato da Wikipedia (it) per quella stagione («Primo turno», «Secondo turno», «Terzo turno», «Quarto turno», «Primo turno eliminatorio» nel 2004/05; «Sedicesimi di finale» nel 1997/98 e 1998/99; «Trentaduesimi di finale», «Sedicesimi di finale» dal 2021/22; poi ottavi, quarti, semifinale, finale). Lo `stage` resta quello di tabellone (`r128`, `r64`, `r32`, `r16`…) e non cambia.
- `stage`: `matchday` (giornata di campionato), `league_phase` (fase campionato di Champions/Europa League), `r1` (primo turno Coppa UEFA), `r64` (trentaduesimi), `r3` (terzo turno Intertoto), `r32` (sedicesimi), `r16` (ottavi), `qf`, `sf`, `final`. Spareggi: `po_sf`, `po_f` (play-off Serie B), `po_uefa` (spareggio UEFA 1998/99 con l'Inter, andata e ritorno), `po_rel` (spareggio salvezza Serie A 2004/05, andata e ritorno con il Parma).
- `number`: numero di giornata per `matchday` e `league_phase`, altrimenti null.
- `leg`: 1 andata, 2 ritorno, null se gara unica.

La **competizione** e il **turno** sono sempre separati: le viste aggregate (per esempio i colori in "Minuti per partita") usano solo `competition`.

### Risultato (`score`)

Tutti i punteggi sono `[casa, trasferta]` (stesso ordine di `home`, `away`).

- `ft`: punteggio dopo i 90′ (recuperi compresi).
- `aet`: punteggio **dopo i supplementari**, cumulativo (comprende i gol dei 90′). `null` se non si sono giocati.
- `pens`: solo la serie dei rigori (es. `[5,4]`). `null` se non ci sono stati.

Esempi: partita normale `ft:[2,1]`; 1-1 ai 90′, 2-2 dopo i supplementari, 5-4 ai rigori → `ft:[1,1], aet:[2,2], pens:[5,4]`.
Nel file Excel e su diretta.it il risultato dopo i rigori somma i tiri dal dischetto (qui sarebbe 7-6): **non va salvato così**.

Per le statistiche: V/N/P si calcola sul punteggio dopo i supplementari se ci sono (altrimenti sui 90′); se ci sono i rigori la partita è un **pareggio**. Gol fatti e subiti escludono i rigori.

Nelle partite `seed` il campo `ft` è già compilato se la partita si è chiusa nei 90′; per le partite finite ai supplementari c'è solo `aet`, per quelle finite ai rigori è tutto `null` fino all'arricchimento.

### Serie di rigori (`shootout`)

Se i tiratori non sono noti (Coppa Italia 2007/08, Bologna–Triestina 3-4 d.c.r.) manca `shootout` e c'è `"shootout_unknown": true`; `score.pens` resta valido.

```json
{ "seq": 1, "n": 1, "team": "OPP", "player": null, "player_name": "Tavares N.", "scored": true }
```

- `seq`: ordine del tiro nella serie; `n`: numero del tiro per quella squadra; `team`: `BOL` o `OPP`; `player`: id (Bologna) o `null`; `scored`: segnato o sbagliato.
- I gol segnati ai rigori non sono mai gol "di partita": restano fuori dalle statistiche. `score.pens` deve coincidere con i tiri segnati (controllato da `check_data.py`).
- Se i minuti dell'Excel erano 90 ma ci sono stati i supplementari (anche senza gol), `score.aet` = `score.ft` e `mins` vanno a 120 (sub-entrati: `120 − m + 1`).

### Eventi (`events`)

Gol:

```json
{ "type": "goal", "min": 72, "extra": null, "team": "BOL", "player": "orsolini-riccardo", "player_name": "Orsolini R.",
  "assist": null, "kind": "penalty" }
```

- `team`: `BOL` o `OPP` = squadra **del giocatore che compie l'evento**. Per un autogol `team` è la squadra dell'autore e `kind` è `own_goal`: il gol conta per l'altra squadra.
- `kind`: `open` (azione/gioco), `penalty`, `own_goal`. (Punizioni dirette ecc. restano `open` finché non serve distinguerle.)
- `player`: id per i giocatori del Bologna; `null` per gli avversari, di cui si salva solo `player_name` come scritto su diretta.it.
- `assist`: id del giocatore del Bologna che ha fatto l'assist, altrimenti null. Per gol avversari null. Stagioni 2005/06, 2006/07 e 2007/08: assist praticamente non rilevati (nessuno nel 2005/06, solo 2 a stagione nelle altre due, da Transfermarkt); non sono dati certi.
- `min` e `extra`: `90+3′` → `min: 90, extra: 3`. Nei supplementari `min` va da 91 a 120 (`105+1′` → `min: 105, extra: 1`). Gol con `min > 90` e senza recupero del 90′ sono dei supplementari.

Cartellini:

```json
{ "type": "card", "card": "yellow", "min": 20, "extra": null, "team": "BOL", "player": "casale-nicolo", "player_name": "Casale N.", "reason": "Atterramento" }
```

- `card`: `yellow`, `red` (rosso diretto), `second_yellow` (doppia ammonizione).
- `reason`: il motivo scritto da diretta.it, se presente.
- `min` e `extra` possono essere `null` **solo per i cartellini (gialli e, in un caso, un doppio giallo)** (stagione 2007/08: la fonte, Transfermarkt, per la maggior parte delle ammonizioni non indica il minuto); in cronologia compare «min. n.d.». Gol e rossi diretti hanno sempre il minuto, con l'eccezione di un rosso diretto a un giocatore avversario senza minuto in Transfermarkt (Cremonese–Bologna 16/05/1993, 1992/93). Un doppio giallo senza minuto (Costa, Bologna–Cittadella 19/08/2006) non toglie il giocatore dai minuti giocati, che restano fino a fine gara. Gli eventi con minuto ignoto stanno in fondo alla lista `events`.

## Minuti (convenzione diretta.it)

`mins` è quello del file Excel e normalmente **non si corregge a mano**; eccezioni decise dal proprietario (2025/26): le due partite con supplementari a 0 gol (Coppa Italia–Lazio, Supercoppa–Inter) e due differenze di 1′/20′ (Fiorentina–Bologna, Como–Bologna) sono state portate ai minuti ricostruiti. La convenzione è: un titolare conta dal 1′, un subentrato dal suo minuto d'ingresso, e il minuto di uscita è incluso:

- titolare mai sostituito: 90 (o 120 se supplementari);
- sostituito al `m`: `m` minuti; subentrato al `m` e rimasto fino alla fine: `90 − m + 1` (`120 − m + 1` con supplementari);
- espulso al `m`: `m` minuti (vale anche per la doppia ammonizione);
- i minuti di recupero non si sommano: un ingresso al 90+2′ vale 1 minuto.

`tools/check_data.py` ricostruisce i minuti da `lineups`, `subs` e cartellini rossi e li confronta con `mins`; le differenze vanno in `data/qa/minutes_diff.csv` (non correggono `mins`).
