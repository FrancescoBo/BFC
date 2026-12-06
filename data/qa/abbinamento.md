# Abbinamento partite diretta.it ↔ seed

Elenco preso da `https://www.diretta.it/squadra/bologna/0M9xNN8N/risultati/` (Serie A, Coppa Italia, Supercoppa, Champions League, Europa League; amichevoli escluse).
Su diretta.it le partite 2024/25 + 2025/26 sono 107, come i seed (51 + 56). Abbinamento per data + competizione + avversario + casa/trasferta.

- Abbinate e con `diretta` compilato: **106 su 107**.
- Punteggio della riga di diretta.it uguale a `excel_score` in tutte le partite chiuse nei 90′.

## Non combaciano

| seed | diretta.it | problema |
|---|---|---|
| `2024-09-28-shakhtar-champions-league` (data 2024-09-28) | Bologna–Shakhtar 0-0, **18/09/2024**, id `dSuJ09iR` | La data del seed è diversa (28/09 invece di 18/09). Il 28/09/2024 diretta.it ha solo Bologna–Atalanta 1-1 (Serie A), già abbinata. Probabile errore di battitura nel seed; **corretto in seguito**: confermato dal proprietario, data e id del seed portati al 18/09/2024 (`2024-09-18-shakhtar-champions-league`), partita arricchita. |

## Nomi avversario diversi (abbinati comunque: data e competizione combaciano)

- Maccabi Tel Aviv (seed) = "M. Tel Aviv" (diretta.it)
- Salisburgo (seed) = "Salzburg"
- Sporting Lisbona (seed) = "Sporting"
- Borussia Dortmund (seed) = "Dortmund"

## Partite con supplementari / rigori (da trattare con attenzione)

| partita | Excel | diretta.it |
|---|---|---|
| Roma–Bologna, EL play-off 19/03/2026 | `3-4 (dts)` | "Dopo Suppl." 3-4 |
| Bologna–Lazio, Coppa Italia 11/02/2026 | `2-5 (dcr)` | "Dopo Rigori" 1-1 (1-4) |
| Bologna–Inter, Supercoppa 19/12/2025 | `4-3 (dcr)` | "Dopo Rigori" 1-1 (3-2) |
