# Partite da verificare

Nessuna: tutte le 107 partite sono `enriched` e passano `tools/check_data.py`.

Risolti in seguito alle indicazioni del proprietario:
- `2024-09-28-shakhtar-champions-league` → data corretta al **18/09/2024** (id ora `2024-09-18-shakhtar-champions-league`), partita arricchita da `dSuJ09iR` (0-0).
- Coppa Italia–Lazio (11/02/2026) e Supercoppa–Inter (19/12/2025): supplementari a 0 gol → `aet` = `ft` = [1,1], `mins` portati a 120′ (sub-entrati `120 − m + 1`).
- Minuti Fiorentina–Bologna (Rowe 23′) e Como–Bologna (Vitik 65′): adottati i minuti ricostruiti.

Da segnalare:
- In 4 partite diretta.it indica come allenatore del Bologna in panchina **Niccolini D.** (verosimilmente Italiano squalificato): Fiorentina–Bologna (`Y7mJJOS7`), Parma–Bologna (`UXT3lekd`), Bologna–Torino (`pvJojd3n`), FCSB–Bologna Europa League (`rkX6hFdk`). Il campo `coach` resta `italiano-vincenzo`, con `coach_note` nelle 4 partite.
- Sulemana I.: nel file Excel la data di nascita era 1993-05-22, su diretta.it 2003-05-22 (nato nel 2003): salvata quella di diretta.it.
- 2026/27: la partita Bologna–Roma del 04/12/2026 non compare ancora su bolognafc.it/storico-stagione/2026-27/ (13 righe su 14): `num` 4113 e `city` Bologna sono provvisori (ricavati dalla sequenza).
- 2026/27: per le 14 partite non c'è il file Excel: `mins` = minuti ricostruiti da formazioni/cambi/rossi (convenzione diretta). Confronto con i totali della pagina rosa di diretta.it: differenze di 0-4 minuti a stagione per giocatore (es. Cambiaghi 1010 vs 1008, Pessina 180 = 180).
- 2026/27: l'allenatore è Tedesco D. nelle prime 4 giornate, Palladino R. dalla 5ª (Bologna–Torino 19/09/2026).
- 2023/24: nessun file Excel: `mins` = minuti ricostruiti da formazioni/cambi/rossi (convenzione diretta, supplementari = 120′). Nessun confronto indipendente sui minuti.
- 2023/24: sul sito del Bologna la tabella salta il numero 3960 (tra 3959 del 22/10/2023 e 3961 del 28/10/2023): i `num` sono quelli del sito.
- 2023/24: anagrafica dei giocatori presa tramite sintesi della pagina diretta.it; per Gasperini T. e Stivanello R. la nazionalità "Italia" potrebbe derivare dal breadcrumb della pagina.
- 2023/24: Fiorentina–Bologna di Coppa Italia (09/01/2024): ordine dei tiri dal dischetto come mostrato da diretta.it (Bologna sempre prima dell'avversario per ogni numero di tiro): l'ordine reale può differire.
- 2008/09: nessun file Excel: `mins` = minuti ricostruiti da formazioni/cambi/rossi (convenzione diretta). Nessun confronto indipendente sui minuti.
- 2008/09: nelle pagine diretta.it di questa stagione la panchina elenca di norma solo i subentrati (non i non utilizzati); fanno eccezione le partite con il layout "campo" (Napoli–Bologna, Chievo–Bologna 24/05, Bologna–Chievo 11/01), dove c'è la panchina completa. In alcune partite i cambi sono solo 2 (Atalanta, Catania, Inter...) o non risultano a pagina.
- 2008/09: allenatori: Arrigoni D. fino a Cagliari–Bologna (02/11/2008), Mihajlovic S. da Bologna–Roma (08/11/2008) fino a Bologna–Siena (11/04/2009), Papadopulo G. da Palermo–Bologna (19/04/2009). Arrigoni D. aggiunto (nascita 28/08/1959, da Wikipedia).
- 2008/09: le 3 partite di Coppa Italia (Bologna–Vicenza 2-0, Bologna–Ascoli 1-0, Roma–Bologna 2-0) non hanno eventi su diretta.it: formazioni, cambi, gol e cartellini da Transfermarkt (minuti letti dalla posizione nella timeline grafica; formazioni confermate con Resto del Carlino ed ESPN). Differenze tra fonti: Mingazzini subentra al 23' a Vicenza (Carlino 21'), Volpi ammonito 13' a Roma (altre fonti 14'), gol di Adailton 89' (RSSSF 88'), Lavecchia entra al 74' (svenskafans 73'), gol di Vucinic 83' e 86' (Sky 88' e 89'). A Vicenza vale Transfermarkt: l'ammonizione di Bernacci riportata dal Carlino non è considerata; il primo giallo di Bottone (Vicenza, espulso al 33') non è salvato. Assist di Valiani (Di Vaio) e Di Vaio (Adailton) da Transfermarkt.
- 2008/09: Confalone S. (02/01/1974), Paonessa G. (18/04/1987) e Coda M. (10/11/1988) non hanno pagina diretta.it collegata nelle partite: anagrafica da Wikipedia/ESPN, `diretta` nullo, ruolo stimato.
- 2008/09: Chievo–Bologna 24/05, Bologna–Chievo 11/01 e Napoli–Bologna 14/02: nomi dei giocatori non collegati su diretta.it, associati all'anagrafica tramite il nome completo.
- 2008/09: `num` e `city` dal sito del Bologna (storico stagione 2008-09, numeri 3338-3378); la tabella del sito riporta per errore "18 gennaio 2008" invece di 2009.
- 2008/09: assist da Transfermarkt (non presenti su diretta.it): 26 assegnati ai gol su azione del Bologna; esclusi quelli sui rigori (Transfermarkt vi indica chi ha subito il fallo). Gol di Di Vaio in Bologna–Juventus (29/10/2008): Transfermarkt indica Carrus come assist e il minuto 75', ma per diretta.it il gol è al 29' e Carrus entra al 67': assist non salvato. Minuti dei gol come da diretta.it; Transfermarkt differisce di 1' in sette gol.
- 2014/15: assist da Transfermarkt (diretta.it non li registra per la Serie B): 32 nuovi, 34 in stagione. Esclusi quelli sui rigori e sugli autogol (Transfermarkt vi indica chi ha subito il fallo o provocato l'autorete). Grafia Ikonomou (Transfermarkt) = Oikonomou. Minuti dei gol come da diretta.it.
