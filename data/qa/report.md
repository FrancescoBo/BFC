# Report controlli

- partite: 107 (arricchite: 106, solo seed: 1)
- errori: 0
- avvisi: 0
- differenze di minuti Excel vs ricostruiti: 2 (vedi minutes_diff.csv)

## Errori

## Avvisi

---

# Rapporto finale della raccolta dati 2024/25 – 2025/26

## Esito
- **106 partite su 107 arricchite** (eventi, formazioni, cambi, risultati 90′/supplementari/rigori) da diretta.it; 0 errori e 0 avvisi in `check_data.py`.
- **1 partita rimasta `seed`**: `2024-09-28-shakhtar-champions-league`. Il seed ha la data 28/09/2024, ma Bologna–Shakhtar 0-0 si è giocata il 18/09/2024 (id `dSuJ09iR`). Non l'ho forzata: dettagli in `da-verificare.md` e `abbinamento.md`.
- Blocchi (un commit ciascuno, salvo Serie A 2025/26 pubblicata anche con un commit intermedio dopo le prime 8 partite): 2024/25 Serie A (38), Champions League (7), Coppa Italia (5); 2025/26 Serie A (38), Europa League (14), Coppa Italia (2), Supercoppa (2).
- Supplementari/rigori: Roma–Bologna EL 19/03/2026 `ft` 3-3, `aet` 3-4; Bologna–Lazio Coppa Italia `ft` 1-1, `pens` 1-4; Bologna–Inter Supercoppa `ft` 1-1, `pens` 3-2. Gli Excel hanno 90′ per Coppa Italia e Supercoppa (niente supplementari).

## Anomalie
- **Minuti** (`minutes_diff.csv`, 2 differenze; i `mins` dell'Excel non sono stati toccati): Fiorentina–Bologna 26/10/2025, Rowe 22′ nell'Excel contro 23′ ricostruiti (convenzione uscita−entrata+1, entra 64′ e esce 86′); Como–Bologna 10/01/2026, Vitik 85′ nell'Excel contro 65′ ricostruiti (entra al 26′ per Lucumí, che nell'Excel ha 26′): probabile refuso nell'Excel (85 al posto di 65).
- Seed Shakhtar con data errata (vedi sopra).
- `tools/check_data.py`: il confronto gol/punteggio usava `home == 'Bologna'`, ma in alcuni seed il nome è `"Bologna "` (spazio finale): ora usa `.strip()`.
- Eventi non salvati perché fuori schema (`eventi-non-salvati.md`): cartellini agli allenatori, gialli/rossi di Fadera, tiri della serie dei rigori, VAR, rigori sbagliati, sostituzioni avversarie.
- Su diretta.it a volte nei dettagli di un incidente c'è un testo lungo dopo il motivo (`incidents_red-card-second | …`): ignorato.

## Icone nuove
Nessuna icona nuova rispetto a quelle già catalogate; in `docs/icone-diretta.md` ho aggiunto le sezioni `SUPPLEMENTARI` e `RIGORI` (punteggio per periodo, "minuto" dei rigori = numero d'ordine del tiro).

## Nuovi giocatori (13, in `players.json`, vedi `nuovi-giocatori.md`)
Bagnolini, Byar, Ilic, Ravaglioli, Happonen, Tomasevic B., Franceschelli, Markovic P., Castaldo, Gnudi, Baroncioni, Lai, Negri. Nazionalità, data di nascita e ruolo (tranne i portieri `P`) non rilevati.

## Verifica di `index.html`
Aperto con server locale e Chrome headless: nessun errore in console (solo il 404 di `favicon.ico`), intestazione "55 giocatori · 107 partite". V–N–P e gol ricalcolati dai dati: 46 V, 29 N, 30 P, 2 pareggi ai rigori (Lazio e Inter), 147 gol fatti e 126 subiti, coerenti con `excel_score` di tutte le 107 partite. Il file Excel e il suo `Foglio2` non sono nel repository né nell'ambiente: le presenze per giocatore sono state ricavate dai `mins` (invariati) e non confrontate direttamente con `Foglio2`.

## Come estenderei ad altre stagioni
- Il lavoro vero è stato l'estrazione: pagine di diretta.it con due layout per le formazioni (con e senza link `/giocatore/slug/ID/`), slug dei giocatori da risolvere, `mid` → URL che richiede lo slug partita (serve la pagina dei risultati con "Mostra più incontri"), memoria della scheda che cresce di ~150 MB a partita (ricaricare ogni ~8 partite) e timeout dei comandi nel browser.
- Automatizzabile: elenco partite + abbinamento ai seed (già script), raccolta partita per partita con riavvio periodico, conversione in schema e controllo con `check_data.py`. Con un browser headless fuori da Chrome si farebbe in una frazione del tempo, ma serve un'autorizzazione esplicita.
- Da pianificare prima: regole per supplementari/rigori, slug mancanti dei giovani/riserve (cercare l'ID sul motore di ricerca di diretta.it) e il trattamento degli allenatori (lo schema non li prevede).
