# Icone degli eventi su diretta.it (scheda "Sintesi")

Nome dell'icona (`svg[data-icon]` dentro `.smv__incident`) → significato → come viene salvato → partita d'esempio (id diretta.it).

| icona | significato | salvato come | esempio |
|---|---|---|---|
| `incidents-goal_soccer` | gol su azione | `goal`, `kind: open` | Bologna–Udinese 18/08/2024 (`4xHh663n`) |
| `incidents_penalty-goal` | gol su rigore | `goal`, `kind: penalty` | Bologna–Udinese (`4xHh663n`), Orsolini 57′ |
| `incidents-goal_soccer-own` | autogol. **La riga compare sul lato della squadra che ne beneficia**, con il nome di chi lo ha segnato | `goal`, `kind: own_goal`, `team` = squadra dell'autore | Monza–Bologna (`n7VN5MCd`), Casale 5′ |
| `incidents_yellow-card` | cartellino giallo | `card`, `card: yellow` | Bologna–Udinese (`4xHh663n`), Okoye 32′ |
| `incidents_red-card` | rosso diretto | `card`, `card: red` | Bologna–Atalanta (`Whh3dzd4`), Lucumí 51′ |
| `incidents_red-card-second` | espulsione per doppia ammonizione (il primo giallo è un evento `yellow-card` a parte) | `card`, `card: second_yellow` | Lazio–Bologna (`StHzEdwH`), Pobega 35′ |
| `incidents_substitution` | sostituzione: primo nome = chi entra (`a.smv__playerName`), secondo = chi esce (`.smv__subDown`) | `subs` (solo Bologna) | Bologna–Udinese (`4xHh663n`) |
| `incidents_penalty-missed` | rigore sbagliato | **non salvato** (lo schema non lo prevede) | Bologna–Udinese (`4xHh663n`), Thauvin 68′ |
| `incidents_var` | decisione VAR (gol annullato ecc.) | **non salvato** | Roma–Bologna (`pbap3uPb`), gol del Bologna annullato al 72′ |

Altri autogol: `S07zFit1` (Verona–Bologna, Castro 88′), `ngME3hD4` (Bologna–Torino, Biraghi 90′: autore avversario, riga sul lato Bologna).

## Altre particolarità

- Il gol ha il risultato parziale in `.smv__incidentHomeScore` / `.smv__incidentAwayScore` e l'assist in `.smv__assist a` (non in `.smv__subIncident`, che contiene "(Rigore)", "(Autogol)", motivi dei cartellini).
- Il motivo del cartellino può avere un'aggiunta: "(Eccesso di Foga, Salterà la prossima partita)": si salva il testo com'è.
- **Cartellini agli allenatori** compaiono come cartellini normali ma senza motivo (es. Italiano V. rosso al 56′ in Bologna–Inter, `2akYwcQj`); non si salvano (vedi `data/qa/eventi-non-salvati.md`).
- Alcune partite hanno un layout diverso nella scheda "Formazioni": i giocatori non hanno il link `/giocatore/slug/ID/` ma solo `data-analytics-player-id` (l'ID) e il nome; lo slug va ricavato da un'altra partita in cui lo stesso ID compare con il link.

## Supplementari e rigori (stagione 2025/26)

- La sintesi è divisa in sezioni con intestazione `1° TEMPO` / `2° TEMPO` e, quando servono, **`SUPPLEMENTARI`** e **`RIGORI`**. Il punteggio nell'intestazione è quello **del solo periodo** (casa – trasferta): `ft` = somma dei due tempi, `aet` = `ft` + supplementari (cumulativo), `pens` = punteggio della sola serie di rigori.
- Esempio supplementari: Roma–Bologna 19/03/2026 (`828yhKAT`): 1° tempo 1-2, 2° tempo 2-1 → `ft` [3,3]; supplementari 0-1 (Cambiaghi 111′) → `aet` [3,4]. In questa sezione i minuti vanno oltre 90 (91…120+3).
- Esempio rigori: Bologna–Lazio Coppa Italia 11/02/2026 (`0KKE2Vjf`), 1-1 dopo 90′, rigori 1-4; Bologna–Inter Supercoppa 19/12/2025 (`WEk4h6tH`), 1-1 dopo 90′, rigori 3-2. In Coppa Italia e Supercoppa non ci sono supplementari (si va ai rigori dopo 90′, in linea con i minuti dell'Excel, tutti ≤ 90).
- Nella sezione `RIGORI` ogni tiro realizzato è una riga con la stessa icona `incidents_penalty-goal`, ma il "minuto" è il **numero d'ordine del tiro** (1, 2, 3…), non un minuto di gioco; i rigori sbagliati non compaiono. Queste righe **non** vanno salvate come gol (altrimenti falserebbero il conteggio gol): il solo risultato dei rigori è in `score.pens`. Le sequenze sono nel log `data/qa/eventi-non-salvati.md`.
