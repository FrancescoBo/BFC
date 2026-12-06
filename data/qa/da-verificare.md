# Partite da verificare

Nessuna: tutte le 107 partite sono `enriched` e passano `tools/check_data.py`.

Risolti in seguito alle indicazioni del proprietario:
- `2024-09-28-shakhtar-champions-league` → data corretta al **18/09/2024** (id ora `2024-09-18-shakhtar-champions-league`), partita arricchita da `dSuJ09iR` (0-0).
- Coppa Italia–Lazio (11/02/2026) e Supercoppa–Inter (19/12/2025): supplementari a 0 gol → `aet` = `ft` = [1,1], `mins` portati a 120′ (sub-entrati `120 − m + 1`).
- Minuti Fiorentina–Bologna (Rowe 23′) e Como–Bologna (Vitik 65′): adottati i minuti ricostruiti.

Da segnalare:
- In 4 partite diretta.it indica come allenatore del Bologna in panchina **Niccolini D.** (verosimilmente Italiano squalificato): Fiorentina–Bologna (`Y7mJJOS7`), Parma–Bologna (`UXT3lekd`), Bologna–Torino (`pvJojd3n`), FCSB–Bologna Europa League (`rkX6hFdk`). Il campo `coach` resta `italiano-vincenzo`, con `coach_note` nelle 4 partite.
- Sulemana I.: nel file Excel la data di nascita era 1993-05-22, su diretta.it 2003-05-22 (nato nel 2003): salvata quella di diretta.it.
