# Report controlli

- partite: 107 (arricchite: 107, solo seed: 0)
- errori: 0
- avvisi: 0
- differenze di minuti Excel vs ricostruiti: 0 (vedi minutes_diff.csv)

## Errori

## Avvisi
# Rapporto finale della raccolta dati 2024/25 – 2025/26 (aggiornato)

## Esito
- **107 partite su 107 arricchite** da diretta.it (eventi, formazioni, cambi, risultati 90′/supplementari/rigori); `check_data.py`: 0 errori, 0 avvisi, 0 differenze di minuti.
- Shakhtar (CL 2024/25): su indicazione del proprietario data e id del seed corretti (18/09/2024, `2024-09-18-shakhtar-champions-league`), 0-0 arricchita da `dSuJ09iR`.
- Supplementari: Roma–Bologna EL 19/03/2026 `ft` 3-3, `aet` 3-4. Coppa Italia–Lazio e Supercoppa–Inter: supplementari a 0 gol, quindi `aet` = `ft` = 1-1 e minuti a 120′ (prima l'Excel aveva 90′); rigori 1-4 e 3-2.
- Rigori della serie salvati in `shootout` (tutti i tiri, anche gli errori), fuori da `events`: non contano come gol nelle statistiche (gol fatti 147, subiti 126, invariati).
- Minuti: adottati quelli ricostruiti per Fiorentina–Bologna (Rowe 23′) e Como–Bologna (Vitik 65′).

## Anagrafica
- Tutti i 55 giocatori hanno nazionalità, data di nascita e ruolo (P/D/C/A) da diretta.it. Le nazionalità e le date già presenti nell'Excel coincidono, tranne **Sulemana I.**: nascita 1993-05-22 nell'Excel, 2003-05-22 su diretta.it (salvata quest'ultima).
- Allenatore: `data/coaches.json` con Vincenzo Italiano (Italia, 10/12/1977, diretta.it `tjY4uUem`); ogni partita ha `coach: italiano-vincenzo`. In 4 partite diretta.it indica in panchina Niccolini D. (FCSB–Bologna EL, Fiorentina–Bologna, Bologna–Torino, Parma–Bologna), verosimilmente per una squalifica: restano con Italiano e un `coach_note`. I 2024/25 e le prime partite 2025/26 non riportavano l'allenatore nella raccolta, quindi per quelle non ho potuto verificare lo stesso caso.

## Altre note
- `check_data.py` ora usa `.strip()` sul nome della squadra di casa (nei seed alcuni hanno `"Bologna "`), controlla `shootout` contro `score.pens` e che ogni partita abbia un allenatore valido.
- Non salvati (fuori schema): cartellini agli allenatori, VAR, sostituzioni avversarie (`eventi-non-salvati.md`).
- Nessuna icona nuova (catalogo in `docs/icone-diretta.md`, con sezioni supplementari e rigori).
- Dashboard: nessun errore in console (solo `favicon.ico` 404), 107 partite, V–N–P e gol coerenti con `excel_score`. Il file Excel e `Foglio2` non sono nel repository: presenze non confrontate direttamente.

## Estensione ad altre stagioni
Il lavoro più lungo è l'estrazione dal browser (due layout delle formazioni, slug da risolvere, memoria che cresce, timeout); si automatizzano elenco, abbinamento, raccolta con riavvio periodico, conversione e controllo. Prima di partire: regole per supplementari/rigori, slug dei giovani, allenatori (ora in `coaches.json`).
