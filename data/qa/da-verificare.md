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
- 2007/08: diretta.it per questa stagione ha solo i risultati (nessuna formazione né evento): tutto il resto (formazioni, panchina, cambi, gol, cartellini) viene da Transfermarkt, unica fonte. I `diretta` delle partite sono gli id dei soli riepiloghi. Le 44 partite (42 di Serie B, 2 di Coppa Italia) hanno 11 titolari; la panchina completa c'è solo dove Transfermarkt ha il layout "con panchina": altrove `bench` contiene i soli subentrati.
- 2007/08: ammonizioni senza minuto: Transfermarkt indica il minuto solo per 6 dei 83 gialli del Bologna (e per pochi gialli degli avversari). Decisione del proprietario: i gialli restano con `min` e `extra` nulli (cronologia «min. n.d.»), nessun minuto inventato. Rossi e doppi gialli (2 rossi, 3 doppi gialli del Bologna) hanno il minuto. Per i doppi gialli non è registrato anche il primo giallo.
- 2007/08: assist da Transfermarkt riletti su tutti i 44 referti: ne sono registrati solo 2 in tutta la stagione (Adailton per Bombardini vs Lecce 06/10/2007; Fava per Marazzina vs AlbinoLeffe 24/11/2007), gli altri gol non hanno assist indicati.
- 2007/08: `num` 3294-3337 verificati sul sito del Bologna (storico stagione 2007-08, ordine cronologico, recuperi della 12ª e 15ª giornata compresi). `city` come sul sito, tranne «La Spezia» e «Ascoli Piceno» (il sito scrive Spezia e Ascoli). Il sito indica «Bologna» come città di Treviso–Bologna (18/03/2008): evidente refuso, la partita si giocò a Treviso (stadio Tenni, secondo Wikipedia e Sky Sports) e `city` è «Treviso». Sul sito la Triestina in Coppa Italia compare con 4-5 d.c.r. (somma dei tiri dal dischetto).
- 2007/08: Coppa Italia, Bologna–Triestina 1-1 d.t.s., 3-4 d.c.r. (18/08/2007): Transfermarkt non aveva cambi, cartellini né rigori; completati dal resoconto di unionetriestina.it (19/08/2007): cambi, ammonizioni, rosso a Castellini (96'), serie dei rigori nell'ordine dei tiri. I minuti del resoconto sono per tempo (es. «15' st» = 60'; «6' pts» = 96'; «48' st» = 90+3'; «5' sts» = 110'). Rigore parato da Antonioli ad Allegretti (112', non salvato). Turni: 14/08 «Sessantaquattresimi di finale» (1° turno), 18/08 «Trentaduesimi di finale» (2° turno). La panchina contiene solo i subentrati. Il sito del Bologna e Wikipedia danno 4-5 (somma dei rigori segnati comprensiva del gol in partita).
- 2007/08: rigori sbagliati o parati (Transfermarkt li rappresenta come cambi con un portiere avversario e non sono stati salvati): Adailton a Cesena (26'), contro il Modena (61') e a Vicenza (18'), Carrus a Spezia (89'), Bucchi contro la Triestina (88').
- 2007/08: giornata 15 (Bologna–Bari) recuperata il 01/12/2007; la 12ª (Ascoli, 04/12) e la 13ª (Modena, 03/11) sono fuori ordine cronologico nel calendario. Allenatore Arrigoni D. in tutte le partite.
- 2007/08: nuovi giocatori senza pagina diretta.it (`diretta` nullo): anagrafica (nascita, nazionalità) da Wikidata, ruolo stimato; per Ferrari L. (Reggio Emilia, centrocampista, 1 ingresso all'89' contro la Triestina) nascita 30/05/1986 da calciozz, playmakerstats e carrierecalciatori; il sito del Bologna riporta invece il 30/05/1985 (da verificare). Colomba D. (Bologna–Mantova, 12/01/2008) confermato da statscrew.
- 2007/08: Francesco Valiani compare tra gli avversari (gol per il Rimini il 26/01/2008) e poi nel Bologna da febbraio; Danilevičius T. tra gli avversari (Grosseto, 10/05/2008: prestito).

## 2006/07 (Serie B + Coppa Italia, 45 partite) — fonte Transfermarkt
- Fonte unica: Transfermarkt (la diretta non ha la stagione → `diretta` nullo, 45 avvisi in check_data). Numerazione 3249–3293 e città dal sito bolognafc.it; città errate sul sito corrette: Pescara, Frosinone, Arezzo (il sito scriveva «Bologna»).
- Coppa Italia 1° turno Bologna–Cittadella 19/08/2006 (2-1 dts): Costa ha ammonizione e doppia ammonizione senza minuto (TM, Wikinews, RSSSF non lo riportano). Doppio giallo salvato con minuto n.d.; i suoi minuti restano fino a fine gara (120') — stima.
- Molti gialli senza minuto (come 2007/08), mostrati «min. n.d.».
- Panchina: nelle partite con report «solo titolari» la panchina contiene solo i subentrati; per le altre i 7 convocati da TM.
- Rigori sbagliati/parati (compaiono su TM come finti cambi, ignorati): Bellucci a Triestina 16/12/2006 (71', Rossi G.), a Rimini 24/02/2007 (71', Handanovič), a Cesena 03/03/2007 (60', Sarti).
- Assist: solo 2 su TM (Mingazzini→Bellucci vs Lecce 31'; Costa→Marazzina vs Sampdoria 28').
- Allenatori: Ulivieri fino a Genoa–Bologna (13/04/2007), poi Cecconi da Bologna–Pescara (17/04/2007).
- Della Rocca: in 2006/07 è Luigi (1984); la presenza in Coppa 2007/08 contro la Triestina resta attribuita a Francesco, da verificare.

## 2005/06 (Serie B + Coppa Italia, 44 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (nessun dato su diretta → `diretta` nullo). Numerazione 3205–3248 e città dal sito bolognafc.it; città errate sul sito corrette per Verona (recupero 3ª giornata, 04/10/2005) e Arezzo (25/03/2006): il sito scriveva «Bologna». Crotone (11/02/2006) città non leggibile sul sito, assunta Crotone.
- Coppa Italia: solo 2 turni (Ravenna–Bologna 0-1 il 07/08/2005; Cesena–Bologna 1-0 il 13/08/2005), come sul sito del Bologna. Turni etichettati come nel 2006/07 (64esimi, 32esimi).
- Bologna–AlbinoLeffe 4-0: il sito del Bologna indica il 30/04/2006, Transfermarkt il 29/04/2006 (sabato): vale Transfermarkt.
- Formazioni: i report Transfermarkt riportano i 7 in panchina solo in alcune gare; altrove la panchina contiene solo i subentrati.
- Quasi tutti i gialli senza minuto (min. n.d.). Assist: nessuno su Transfermarkt per la stagione.
- Allenatori: Ulivieri fino alla 14ª giornata, Mandorlini dalla 15ª (14/11/2005) alla 31ª, poi di nuovo Ulivieri dalla 32ª (11/03/2006).

## 2004/05 (Serie A + Coppa Italia + spareggio salvezza, 44 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (nessun dato su diretta → `diretta` nullo). Numerazione 3161–3204 e città dal sito bolognafc.it.
- Coppa Italia: due turni a doppia gara (Ternana, poi ottavi con l'Inter), etichettati «Sedicesimi/Ottavi di finale - Andata/Ritorno» (il turno con la Ternana precede direttamente gli ottavi; Transfermarkt lo chiama «2° turno», dal sito del Bologna «primo turno»: nome da verificare). Andata con la Ternana: Transfermarkt 15/09/2004 (mercoledì), sito del Bologna 14/09/2004: vale Transfermarkt.
- Spareggio salvezza con il Parma (14/06 e 18/06/2005): competizione «Serie A», turno `po_rel` (andata/ritorno). Nelle schede aggregate Serie A queste due gare sono contate con le altre di Serie A (come i play-off di Serie B).
- Assist: presenti su Transfermarkt per questa stagione (29 su 42 gol); esclusi quelli sui rigori (Transfermarkt vi indica chi ha subito il fallo). Molti gialli senza minuto (min. n.d.).
- Allenatore: Mazzone in tutte le partite. Giocatori «Juarez» senza nome proprio (come Adaílton).

## 2003/04 (Serie A a 34 giornate + Coppa Italia, 38 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt per formazioni, gol, cambi e cartellini (`diretta` nullo → 38 avvisi). Numerazione 3123–3160 e città dal sito bolognafc.it (che elenca la 16ª giornata prima della 15ª, ma la numerazione è cronologica).
- Coppa Italia: Brindisi (andata 02/10 fuori, ritorno 29/10) e ottavi con l'Udinese (03/12 in casa, 18/12 a Udine), etichettati «Sedicesimi/Ottavi di finale - Andata/Ritorno» (il primo turno è chiamato «1° turno» dalle fonti: nome da verificare).
- 24ª giornata Bologna-Lazio recuperata il 25/03/2004 (numero 3152 sul sito, tra la 26ª e la 27ª).
- Autogol: Rossini (Bologna, a Perugia 19/10), Dabo (Lazio) e Bilica (Ancona) a favore del Bologna. 17 eventi senza minuto (soprattutto gialli).
- Assist presenti su Transfermarkt (32 su 48 gol, esclusi rigori e autogol). Allenatore: Mazzone.

## 2002/03 (Serie A + Coppa Italia + Coppa Intertoto, 42 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 3081–3122 e città dal sito bolognafc.it; i numeri 3117 e 3118 (Modena, Chievo) compaiono nella pagina 2003/04 del sito.
- Coppa Intertoto 2002 (nuova competizione nei dati, sigla INT): terzo turno con il BATE Borisov, semifinale con il Teplice, finale persa col Fulham (andata 2-2, ritorno 1-3 a Londra); turni a doppia gara.
- 1ª giornata col Torino recuperata il 06/11/2002 (la squadra era impegnata in Intertoto). Udinese 8ª giornata: Transfermarkt 02/11/2002, sito del Bologna 03/11/2002 → usato Transfermarkt.
- Coppa Italia: ottavi col Vicenza (1-1 a Vicenza, 0-2 a Bologna).
- 122 eventi (quasi tutti cartellini) senza minuto (min. n.d.); assist presenti su Transfermarkt (esclusi rigori e autogol).
- Allenatore Guidolin in tutte le partite. Giocatori nuovi anche Ardito, Cruz (Julio), Gohouri, Womé, Vanoli, Paramatti, Falcone, Salvetti, Goretti, Frara.

## 2001/02 (Serie A + Coppa Italia, 38 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 3043–3080 e città dal sito bolognafc.it.
- Juventus-Bologna (8ª giornata): Transfermarkt 20/10/2001, sito del Bologna 21/10/2001 → usato Transfermarkt. 6ª giornata con l'Udinese recuperata il 19/12/2001.
- Coppa Italia: doppia sfida con l'Empoli (4-1 fuori, 1-3 in casa) e ottavi con l'Atalanta (2-2 in casa, 0-0 a Bergamo): etichettati «Sedicesimi/Ottavi di finale - Andata/Ritorno» (Transfermarkt li chiama «1° turno» e «2° turno»).
- 176 eventi senza minuto (quasi tutti cartellini); assist presenti su Transfermarkt (27 su 47 gol, esclusi rigori e autogol). Autogol: Tarantino (Bologna) con la Juventus; Petruzzi (Brescia) a favore del Bologna.
- Allenatore Guidolin in tutte le partite. Il giocatore «Claiton» ha un solo nome (come Adailton).

## 2000/01 (Serie A + Coppa Italia, 36 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 3007–3042 e città dal sito bolognafc.it.
- Roma-Bologna (1ª giornata): il sito del Bologna indica «Bologna» come città, evidente errore: usato Roma. Inter-Bologna (34ª giornata, 17/06/2001): giocata a Bari su campo neutro, Inter squadra di casa.
- Coppa Italia: doppia sfida con il Venezia (2-2 a Venezia, 0-1 a Bologna), eliminazione. È il «secondo turno» (8 incontri tra Serie A 9ª-14ª, le prime due di B e le vincitrici dei gironi); etichettato «Sedicesimi di finale - Andata/Ritorno» come turno che precede gli ottavi: nome da verificare.
- 163 eventi senza minuto (quasi tutti cartellini); assist presenti su Transfermarkt (34 su 52 gol, esclusi rigori e autogol). Autogol: Castellini (Roma) e Falcone (Verona) per gli avversari; Baldini (Napoli) a favore del Bologna.
- Allenatore Guidolin in tutte le partite. Piacentini (gol vittoria col Milan al 90+4) non aveva scheda: nata da Transfermarkt.

## 1999/00 (Serie A, Coppa Italia e Coppa UEFA, 44 partite) — fonte Transfermarkt

- Sampdoria-Bologna di Coppa Italia: giocata il 12/10/1999 (nel file era il 13), sospesa al 5' della ripresa (50') per lanci di oggetti contro Pagliuca e assegnata 0-2 a tavolino. Formazione e gol da La Stampa del 13/10/1999 (p. 33). Ai titolari sono contati 50 minuti; il gol di Andersson al 9' non è registrato perché il risultato è a tavolino.
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 2963–3006 e città dal sito bolognafc.it. Allenatori: Sergio Buso fino a Bologna–Verona e alla Coppa Italia con la Sampdoria (26/10/1999), poi Guidolin dal 30/10 (Venezia–Bologna). La data di nascita di Buso (03/04/1950) viene da Transfermarkt.
- **Sampdoria–Bologna (Coppa Italia, andata, 13/10/1999)**: non giocata, 0-2 a tavolino. Salvata come partita `seed` (solo risultato, senza formazioni né eventi), numero 2970 come sul sito del Bologna. Data 13/10 (Transfermarkt e sito); altre fonti indicano 11 o 12/10.
- Date: seguito Transfermarkt dove il sito del Bologna differisce di un giorno: Bologna–Bari 15/01 (sito 16/01), Bologna–Milan 12/02 (sito 13/02), Bologna–Udinese 25/03 (sito 26/03), Juventus–Bologna 04/12 (sito 05/12), Bologna–Sampdoria 26/10 (sito 27/10).
- Bologna–Inter (Coppa Italia, ottavi, ritorno, 15/12/1999): il sito indica «Milano», ma Transfermarkt la dà in casa (Dall'Ara): messa a Bologna.
- Turni: Coppa Italia «2° turno» → Sedicesimi di finale (turno prima degli ottavi). Coppa UEFA: «2° turno» (Anderlecht) → Trentaduesimi, «3° turno» (Galatasaray) → Sedicesimi, come indica anche il sito; il «1° turno» (Zenit, 96 squadre) resta «Primo turno» perché non corrisponde a una frazione di tabellone.
- **John Mensah** (id Transfermarkt 5917): Transfermarkt associa alla rosa 1999/00 un giocatore nato nel 1982 (Ghana). Preso com'è; nome e data sono da controllare.
- Autogol: Ingesson (Parma, 83′), Dal Canto (Cagliari), Paganin (Juventus) per gli avversari; Savino, Bilica e Crasson a favore del Bologna. Verona–Bologna 05/03/2000: Transfermarkt non riporta la panchina, aggiunti solo i due subentrati.
- Un solo rigore con assist indicato (Fontolan per Ingesson, Inter 15/12): scartato come per le altre stagioni. Gli eventi senza minuto (quasi tutti cartellini) restano a «Minuto non noto».
- Ferrari A. (portiere nato nel 1977) ha slug `ferrari-andrea-1977` per distinguerlo da Ferrari A. (portiere, 1986) di 2000/01.

## 1998/99 (Serie A, Coppa Italia, Coppa UEFA, Coppa Intertoto e spareggio UEFA, 60 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 2903–2962 dal sito bolognafc.it. Allenatore Carlo Mazzone in tutte le partite.
- Intertoto: vittoria finale sul Ruch Chorzów (terzo turno col National Bucarest, semifinale con la Sampdoria). Nomi squadre come sul sito del Bologna (National Bucarest, Ruch Chorzów).
- Turni: Coppa Italia «2° turno» di Transfermarkt (Reggina) → Sedicesimi di finale, poi Ottavi (Sampdoria), Quarti (Juventus), Semifinale (Fiorentina); il sito del Bologna li chiama «1° turno» e «2° turno». Coppa UEFA: Trentaduesimi (Sporting), Sedicesimi (Slavia Praga), Ottavi (Betis), Quarti (Lione), Semifinale (Marsiglia), come sul sito.
- **Fiorentina–Bologna (Coppa Italia, semifinale, ritorno, 10/03/1999)**: doppietta di Binotto (18′, 64′) per lo 0-2 al 90′, poi supplementari con i gol viola di Repka (98′) e Rui Costa (rigore, 118′): `ft` 0-2, `aet` 2-2, minuti calcolati fino al 120′. Il Bologna perde la semifinale (andata 0-2 in casa).
- Spareggio UEFA con l'Inter: andata 27/05/1999 (Transfermarkt; il sito indica il 28/05), ritorno 30/05, entrambe vinte (2-1). Competizione «Serie A», turno `po_uefa`.
- Città: il sito del Bologna riporta «Bergamo» per Sampdoria–Bologna (Coppa Italia, 28/10) e per Bologna–Sampdoria (11/11), e «Bologna» per Sampdoria–Bologna di campionato (10/01): errori evidenti, messe Genova, Bologna, Genova.
- Panchina non riportata da Transfermarkt in Empoli–Bologna, Bologna–Slavia Praga, Bologna–Lione e Bologna–Sampdoria (16/05): aggiunti alla panchina solo i subentrati.
- Autogol: Mangone (Piacenza), Paramatti (Salernitana) e Magoni (Milan) per gli avversari; Bergomi (Inter) a favore del Bologna. Un solo rigore con assist indicato (Signori per se stesso, Ruch Chorzów), scartato. 170 eventi senza minuto (quasi tutti cartellini) restano a «Minuto non noto».
- Giocatori nuovi da Transfermarkt, tra cui Cappioli, Mangone, Magoni, Bettarini, Maini (Giampiero, da non confondere con Marco), Simutenkov e Foschini (Antonio, diverso da Marco).

## 1997/98 (Serie A e Coppa Italia, 38 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 2865–2902 dal sito bolognafc.it. Allenatore Renzo Ulivieri in tutte le partite; Serie A: 12 V, 12 N, 10 P, 48 punti (8° posto, come su Transfermarkt).
- **Bologna–Atalanta (Coppa Italia, ottavi, ritorno, 19/11/1997)**: 3-1 al 90′ e nei supplementari (andata persa 1-3 a Bergamo, 4-4 complessivo), poi rigori persi 1-3 (Sgrò e Torrisi sbagliano, Gallo, Baggio, Lucarelli, Dundjerski a segno, Paramatti e Kallon sbagliano): `ft` 3-1, `aet` 3-1, `pens` 1-3, serie completa in `shootout`. Transfermarkt riporta sul calendario il 4:4 complessivo.
- Turni: «2° turno» di Transfermarkt (Ravenna) → Sedicesimi di finale; poi Ottavi (Atalanta). Il sito del Bologna li chiama «2° turno» e «3° turno».
- Bologna–Inter (Serie A, 2ª giornata): data 14/09/1997 per Transfermarkt, 13/09 per il sito del Bologna (tenuta quella di Transfermarkt).
- Panchina e formazioni complete per tutte le partite; 158 eventi senza minuto (quasi tutti cartellini) restano a «Minuto non noto».
- Autogol: D'Aloisio (Ravenna) e Marocchi (Bologna, contro il Brescia) e Mangone (Bologna, contro il Bari); rigori senza assist.
- Giocatori nuovi da Transfermarkt (16): tra cui Roberto Baggio, Kallon, Shalimov, Pavone, Bonomi, Martínez.

## 1996/97 (Serie A e Coppa Italia, 40 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 2825–2864 dal sito bolognafc.it. Allenatore Renzo Ulivieri in tutte le partite; Serie A: 13 V, 10 N, 11 P, 49 punti (7° posto, come su Transfermarkt).
- **9 partite con solo i titolari** (senza panchina): Coppa Italia (Torino, quarti con la Cremonese andata e ritorno) e Serie A (giornate 9 Reggiana, 26 Reggiana, 30 Cagliari, 31 Perugia, 32 Vicenza, 34 Inter). Su Transfermarkt il tabellino non ha le liste dei titolari/panchina, ma la sezione «Modulo» elenca gli 11 titolari: usati quelli. La panchina non è disponibile (i subentrati sono comunque nei cambi). Controllo: ogni cambio è coerente con i titolari (nessun «pseudo-cambio»); per Reggiana–Bologna del 17/11/1996 i titolari coincidono con quelli ricavati dai minuti FBref.
- Coppa Italia: turni a gara unica (Torino, Fiorentina) senza andata/ritorno; «2° turno» di Transfermarkt → Sedicesimi di finale, poi Ottavi; quarti e semifinale (persa col Vicenza, 0-1 e 1-1) in andata e ritorno. Il sito del Bologna li chiama «2° turno» e «3° turno».
- Date: ritorno dei quarti con la Cremonese 27/11/1996 per Transfermarkt, 26/11 per il sito (tenuta quella di Transfermarkt).
- Città: Atalanta–Bologna (13/04/1997) segnata dal sito come «Bologna», ma si è giocata a Bergamo (messa Bergamo).
- Autogol: Casazza (Torino), Fortunato (Atalanta), Pascolo (Cagliari) e Firicano (Fiorentina) a favore del Bologna; De Marchi (Fiorentina) e Torrisi (Atalanta) contro il Bologna. Rigori con assist indicato scartati.
- 140 eventi senza minuto (quasi tutti cartellini) restano a «Minuto non noto».
- Giocatori nuovi da Transfermarkt (13): tra cui De Marchi, Scapolo, Cardone, Tarozzi, Schenardi, Gnudi, Vaira.

## 1994/95 (Serie C1 girone A, Coppa Italia e Coppa Italia Serie C, 41 partite) — fonte Transfermarkt
- Allenatore Renzo Ulivieri (subentrato a Edoardo Reja). Numerazione 2739–2779 dal sito bolognafc.it. Competizioni nuove: `Serie C1` (34 giornate) e `Coppa Italia Serie C` (terzo turno con l'Empoli, ottavi con il Livorno, quarti con il Casarano), che è un'altra competizione rispetto alla Coppa Italia.
- 35 partite arricchite da Transfermarkt (titolari dal «Modulo», gol e cambi con minuto). Nessuna panchina: restano solo i subentrati. Le 6 partite di Coppa Italia Serie C non sono su Transfermarkt: restano `seed` (punteggio, senza formazioni), ma con i soli gol come eventi, con i minuti presi da Wikipedia (pagina «Bologna Football Club 1909 1994-1995», aperta dal browser) e confermati dal sito della società: Empoli 26/10 (Doni, Cecconi; Nicoletti), Empoli 08/12 (Cecconi), Livorno 18/01 (Sacchetti, Nervo; Rubinacci, Bagnoli su rigore), Casarano 22/03 (Francioso, Passoni). I gol dei giocatori del Bologna contano nelle statistiche; i nomi degli avversari sono solo cognomi. Cecconi a Empoli (08/12, 71') su rigore.
- Cartellini: Transfermarkt li riporta solo in 4 partite (Crevalcore 16/10 e 19/03, Alessandria 14/01 e 02/04), senza minuto; in tutte le altre non risultano, ma non significa che non ci siano stati. Assist: solo 3 gol (due partite con il Crevalcore).
- Date: Alessandria–Bologna 14/01/1995 (rinviata dal 06/11/1994 per l'alluvione del Tanaro, come dice anche Wikipedia; il sito della società riporta ancora il 06/11); Spezia–Bologna 31/12/1994 per Transfermarkt (30/12 per il sito); Palazzolo–Bologna 08/01/1995 per Transfermarkt (15/01 per il sito). Tenute le date di Transfermarkt.
- Dati scartati perché incoerenti: Bologna–Pro Sesto 18/12/1994, secondo cambio di Fasce al 76' (era già entrato al 16'); Spezia–Bologna 31/12/1994, cambio di Savi per il portiere Marchioro al 77'.
- Giocatori nuovi da Transfermarkt (9): Marsan, Bucchioni, Presicci, Sacchetti, Troscè, Fasce, Palmieri, Cecconi, Cervellati.
- Coppa Italia 21/08/1994: «1° turno» → trentaduesimi di finale, coerente con le stagioni successive.

## 1995/96 (Serie B e Coppa Italia, 45 partite) — fonte Transfermarkt
- Fonte unica Transfermarkt (`diretta` nullo). Numerazione 2780–2824 dal sito bolognafc.it. Allenatore Renzo Ulivieri in tutte le partite; Serie B: 16 V, 17 N, 5 P, 65 punti (2° posto su Transfermarkt).
- Titolari dal «Modulo» di Transfermarkt; la panchina non è nota (restano solo i subentrati, presi dai cambi). I cartellini compaiono solo in alcune partite: i totali dei cartellini di questa stagione sono probabilmente incompleti. Assist: uno solo (Cesena–Bologna 2-3).
- Coppa Italia: «1° turno» → Trentaduesimi di finale, «2° turno» → Sedicesimi di finale, poi Ottavi (tutti a gara unica); quarti (Milan) e semifinali (Atalanta) in andata e ritorno. Quarti di ritorno a Milano 1-1 dopo i supplementari, rigori 6-7 (Bologna qualificato): sequenza completa dei 16 rigori da Transfermarkt.
- Date: Fidelis Andria–Bologna 27/08/1995 per Transfermarkt, 28/08 per il sito; Bologna–Cesena 09/12/1995 per Transfermarkt, 10/12 per il sito (tenute quelle di Transfermarkt). Le semifinali sono datate 1995 per errore sul sito (sono del febbraio 1996).
- Quarti di ritorno (Milan–Bologna, 13/12/1995): sul Modulo di Transfermarkt titolari e panchina sono nello stesso elenco; titolari = i primi 11, controllati con i cambi.
- Autogol a favore del Bologna: Lombardo (Perugia), Tentoni (Ancona), De Paola (Cosenza), Paganin (Atalanta), Baresi (Milan).
- 15 eventi senza minuto (quasi tutti cartellini di Coppa Italia) restano a «Minuto non noto».
- Giocatori nuovi da Transfermarkt (10): Marchioro, Lombardi, Valtolina, Cornacchini, Savi, Bosi, Morello, Pergolizzi, G. Bresciani, Doni.
- Cartellini integrati dalle note de l'Unità (archivio.unita.news, edizioni del lunedì; OCR rumoroso, nomi senza minuto → «Minuto non noto»): Salernitana–Bologna 10/09/1995 (Torrisi, Scapolo; Breda, De Silvestro), Bologna–Reggina 17/09/1995 (Bosi, Valtolina; Ceramicola, Aglietti, Marin), Bologna–Pescara 01/10/1995 (Bresciani, De Marchi; Carnevale, Nobile, Praticò, Gelsi), Chievo–Bologna 07/01/1996 (Paramatti, Morello, Pergolizzi; Melosi, Carparelli). Le altre 28 partite senza cartellini restano senza fonte (nota aggiunta in «Dati e convenzioni»; calcio-seriea.net ha i tabellini ma non è raggiungibile): le pagine de l'Unità non sono indicizzate in modo da trovarle.

- Nomi dei turni di Coppa Italia: uniformati a quelli di Wikipedia (it) per ogni stagione («Primo turno», «Secondo turno», … fino al «Quarto turno»; poi ottavi, quarti, ecc.). Le note sopra che parlano di «nome da verificare» o di «Sedicesimi/Sessantaquattresimi» si riferiscono alle vecchie etichette per frazione di tabellone, ora sostituite; lo `stage` nei dati non è cambiato.

## 1993/94 (Coppa Italia, Coppa Italia Serie C, Serie C1 girone A e play-off, 39 partite) — fonte Transfermarkt
- Allenatori Alberto Zaccheroni (Coppa Italia e giornate 1-12) ed Edoardo Reja (dalla 13ª e play-off). Numerazione 2700–2738 dedotta per continuità con il 1994/95 (che parte da 2739), non verificata sul sito bolognafc.it (non raggiungibile).
- Bologna 4° con 58 punti (17 V, 7 N, 10 P, 41-26): coincide con la classifica di Wikipedia. Semifinali play-off con la SPAL: 0-2 (05/06/1994) e 1-0 a Ferrara (12/06), SPAL passa; vince il Como.
- Spal–Bologna 10/10/1993: formazione dalla pagina Transfermarkt (tabella letta a parte). Bologna–Empoli 30/10/1993: solo 10 titolari su Transfermarkt (11° non noto; eccezione nel controllo dei dati).
- Cartellini: Transfermarkt li riporta solo in Spal–Bologna (5ª, senza minuto), Bologna–Fiorenzuola (12ª, senza minuto salvo il rosso a Lorusso all'86') e Fiorenzuola–Bologna (29ª, con minuto).
- Risultati di altre squadre: 5 partite di Transfermarkt (giornate 1, 4, 14 ×3) differivano dalla matrice di Wikipedia; per la classifica e il grafico si usano i risultati di Wikipedia (i punti tornano con la classifica finale).
- Coppa Italia 1993/94: date dei turni a due partite approssimate (Worldfootball: 06/10 e 27/10, 01/12 e 15/12, 05/01 e 26/01, 09/02 e 24/02, 06/04 e 20/04); primo turno tutto il 22/08/1993.
- Play-off: ritorno Mantova–Como indicato da Wikipedia il 16/06/1994.
- Coppa Italia Serie C 1993/94 (non su Transfermarkt; Wikipedia, pagina della competizione e della stagione): il Bologna, uscito al primo turno di Coppa Italia, entra ai sedicesimi con il Montevarchi: 24/11/1993 Bologna–Montevarchi 1-0 (Ermini 50'), 08/12/1993 Montevarchi–Bologna 1-0 dts (Scattini 84'), rigori 4-2 per il Montevarchi. Il tabellone della competizione dà «2-4 dcr» e il testo della stagione «4-2», mentre il riquadro della partita riporta «5-3»: tenuto 4-2. Partite `seed`, senza formazioni. Date delle altre sfide dei turni approssimate (intervalli ufficiali).

## 1992/93 (Serie B e Coppa Italia, 39 partite) — fonte Transfermarkt
- Allenatori Eugenio Bersellini (Coppa Italia e fino alla 22ª giornata circa), Aldo Cerantola e Romano Fogli (ultime giornate): presi dal campo «allenatore» di Transfermarkt per ogni partita. Numerazione 2661–2699 e città verificate su bolognafc.it/storico-stagione/1992-93/ (39 partite, stessi avversari e risultati). Differenze del sito: Bologna–Padova (2686) e Andria–Bologna (2687) sono elencate in ordine inverso rispetto a Transfermarkt (Andria–Bologna 07/03/1993, Padova–Bologna 14/03/1993, 25ª e 26ª); i numeri seguono il sito, quindi 2687 precede 2686 in ordine di data. Cesena–Bologna: il sito dice 11/04/1993, Transfermarkt 10/04 (tenuta quest'ultima).
- Bologna 18° con 30 punti (9 V, 12 N, 17 P, 38-55), retrocesso in C1: coincide con la classifica di Wikipedia; tutti i 380 risultati del campionato di Transfermarkt coincidono con la tabella dei risultati di Wikipedia. In Serie B la vittoria valeva 2 punti.
- Coppa Italia 23/08/1992: Monza–Bologna 0-0 dopo 90', 1-0 ai supplementari (gol di Del Piano al 99'), come da Wikipedia. Date degli altri incontri dei turni approssimate; Messina–Cesena (1° turno) e Atalanta–Venezia (andata del 2° turno) assegnate a tavolino 0-2.
- Autogol: Bucaro (Cesena–Bologna 1-0, 2') e Gualco (Cremonese–Bologna 2-2, 65') a favore dell'avversario. Cremonese–Bologna: rosso a Maspero senza minuto (unico rosso senza minuto: ammesso nel controllo dati).
- Bologna–Bari 2-3 (28ª): Transfermarkt dà un rosso all'89' a Pilato, portiere non in campo (né titolare né subentrato): tenuto così, da verificare.
- Cartellini: molti senza minuto (nel campionato 1992/93 Transfermarkt non lo indica per quasi tutti i gialli).

## 1991/92 (Serie B e Coppa Italia, 40 partite) — fonte Transfermarkt
- Allenatori Luigi Maifredi (Coppa Italia e fino alla 9ª giornata di campionato circa) e Nedo Sonetti (dalla 10ª, Udinese-Bologna 17/11/1991), presi dal campo «allenatore» di Transfermarkt per ogni partita.
- Numerazione 2621–2660 e città verificate su bolognafc.it/storico-stagione/1991-92/ (stesse 40 partite, avversari e risultati). Differenza: il ritorno di Coppa Italia ad Andria è datato 25/08/1991 sul sito, 24/08 su Transfermarkt (tenuta quest'ultima).
- Bologna 11º con 36 punti (12 V, 12 N, 14 P, 37-41): coincide con la classifica di Transfermarkt; i 38 risultati del Bologna coincidono con le pagine delle giornate. Ordine a parità di punti: quello di Transfermarkt (Venezia/Taranto a 35 sistemate come da Wikipedia: Venezia 15ª, Taranto 16ª, Casertana 17ª, Palermo 18ª); in Wikipedia la classifica finale non era leggibile.
- Coppa Italia: tabellone da Wikipedia in inglese (le date non vi sono): date approssimate per i turni, esatte solo per le gare del Parma (worldfootball.net). Le gare ai supplementari riportano il risultato finale.
- Autogol di avversari registrati da Transfermarkt come gol del Bologna e corretti: Leoni (Fidelis Andria) 21/08/1991, Luzardi (Brescia) 16/02/1992, Giusti (Lucchese) 23/02/1992, Giuliani (Udinese) 18/04/1992; da verificare con altre fonti. Autogol Bologna: Villa (2) e Mariani.
- Cartellini quasi tutti assenti su Transfermarkt per il campionato 1991/92 (solo 11 eventi): i dati di ammonizioni/espulsioni della stagione sono incompleti.

## 1945/46
- Campionato Alta Italia: Transfermarkt (saison_id 1945); presenze coincidenti con it.wikipedia per tutti i 22 giocatori; risultati coincidenti con RSSSF.
- Coppa Alta Italia (13 gare): it.wikipedia, senza formazioni tranne la finale di ritorno (Corriere dello Sport del Lunedì, 5/8/1946, p. 4; nessuna sostituzione, 90' a tutti). La Biblioteca Salaborsa elenca Todeschini e Reguzzoni al posto di Marchi e Taiti: si è seguito il giornale.
- Finale di andata 28/7: formazione dal Corriere dello Sport del Lunedì, 29/7/1946, p. 4. Per le altre 11 gare le formazioni non sono state trovate: nelle pagine controllate dell'emeroteca CONI il Corriere dello Sport dà solo i risultati. Da cercare in giornali di Bologna o del Nord. Wikipedia è incoerente sui totali: statistiche 11 V e 2 N (42-12), risultati elencati 12 V e 1 N (42-11); riga Bologna del girone H 6-1-0 25-4 contro 7-0-0 27-6 dei risultati. Controllare in particolare Vicenza-Bologna 7/7/1946 (1-2).
- Allenatore della 1ª giornata (Schiavio su Transfermarkt, Popovic su Wikipedia) e della coppa (assunto Schiavio) da verificare.
- Data di nascita di Popovic non trovata.
- Numerazione 790-828 ricavata a ritroso.

## 1946/47
- Partite del Bologna da Transfermarkt (saison_id 1946): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 38 gare.
- Bologna-Brescia 8/6/1947: 0-2 a tavolino (RSSSF); marcatori non registrati.
- Allenatore: Viola per le prime 37 gare, Lelovics nell'ultima (Transfermarkt).
- Numerazione 829-866 ricavata a ritroso.

## 1947/48
- Partite del Bologna da Transfermarkt (saison_id 1947): titolari, marcatori, minuti; nessun cambio del Bologna. Risultati coincidenti con RSSSF per tutte le 40 gare.
- Bologna-Inter 27/5/1948: marcatore assente su Transfermarkt; Mike 67' da RSSSF e inter.it.
- Numerazione 867-906 ricavata a ritroso.

## 1948/49
- Partite del Bologna da Transfermarkt (saison_id 1948): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 38 gare.
- Juventus-Bologna 24/4/1949: 2-0 a tavolino (RSSSF); marcatori del campo non registrati.
- Bologna-Inter 17/4/1949, gol del 34': Marchi (Transfermarkt) o Mike (RSSSF).
- Mike: 20 reti dai tabellini Transfermarkt; statscrew ne riporta 23. Da chiarire se contano anche i gol della gara assegnata a tavolino.
- Numerazione 907-944 ricavata a ritroso.

## 1949/50
- Partite del Bologna da Transfermarkt (saison_id 1949): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 38 gare.
- Bologna-Novara 16/10/1949: Transfermarkt ha solo 10 titolari; aggiunto Cappello, ricavato dal totale di 26 presenze (RSSSF, national-football-teams). Da confermare con un tabellino.
- Numerazione 945-982 ricavata a ritroso.

## 1950/51
- Partite del Bologna da Transfermarkt (saison_id 1950): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 38 gare.
- Udinese-Bologna 12/11/1950: minuto del gol di Cervellati non leggibile su Transfermarkt.
- Numerazione 983-1020 ricavata a ritroso.

## 1951/52
- Partite del Bologna da Transfermarkt (saison_id 1951): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 38 gare salvo Novara-Bologna (TM 0-0 con gol di Piola; RSSSF 1-0).
- Legnano-Bologna 3/2/1952: 0-2 a tavolino; risultato del campo e marcatori non noti. Formazione da Transfermarkt.
- Allenatori per partita da Transfermarkt (Crawford, Sansone, Galluzzi, Lelovics), con alternanze nelle prime nove giornate: da confermare.
- Numerazione 1021-1058 ricavata a ritroso.

## 1952/53
- Partite del Bologna da Transfermarkt (saison_id 1952): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 34 gare.
- Udinese-Bologna 10/5/1953: 0-2 a tavolino; risultato del campo e marcatori non noti. Formazione da Transfermarkt.
- Torino-Palermo 30/11/1952: 3-0 (RSSSF, TuttoMercatoWeb) o 3-1 (worldfootball, e torna con la classifica di Wikipedia e RSSSF).
- Numerazione 1059-1092 ricavata a ritroso.

## 1953/54
- Partite del Bologna da Transfermarkt (saison_id 1953): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 34 gare.
- Torino: 33 punti (Wikipedia, TuttoMercatoWeb), RSSSF indica 32.
- Bologna-Udinese (30ª giornata): 1/5/1954 da Transfermarkt, la giornata RSSSF è del 2/5: da confermare.
- Numerazione 1093-1126 ricavata a ritroso.

## 1954/55
- Serie A e Mitropa da Transfermarkt (saison_id 1954): titolari, marcatori, minuti; nessun cambio. Risultati di campionato coincidenti con RSSSF per tutte le 34 gare.
- Bologna-Udinese 13/3/1955: gol al 9' a Pivatelli (RSSSF; torna con le sue 17 reti in campionato), Transfermarkt indica Pozzan.
- Fiorentina-Bologna 2/1/1955: 0-2 a tavolino; risultato del campo e marcatori non noti. Formazione da Transfermarkt.
- Mitropa (6 e 10/7/1955): formazioni, marcatori e minuti solo da Transfermarkt.
- Numerazione 1127-1162 ricavata a ritroso.

## 1955/56
- Partite del Bologna da Transfermarkt (saison_id 1955): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 34 gare.
- Atalanta-Bologna: usato il 4/12/1955 (RSSSF, e il calendario della 10ª giornata), Transfermarkt indica il 20/11.
- Genoa-Bologna: 12/2/1956 (Transfermarkt), la giornata RSSSF è del 5/2: probabile rinvio, da confermare.
- Numerazione 1163-1196 ricavata a ritroso.

## 1956/57
- Partite del Bologna da Transfermarkt (saison_id 1956): titolari, marcatori, minuti; nessun cambio. Risultati coincidenti con RSSSF per tutte le 34 gare.
- Retrocessione di Triestina e Palermo: non indicata da RSSSF, dedotta dalle partecipanti 1957/58.
- Numerazione 1197-1230 ricavata a ritroso.

## 1957/58
- Partite del Bologna da Transfermarkt (saison_id 1957): titolari, cambi, marcatori, minuti (ricavati dall'icona dell'orologio). Marcatori e risultati di Serie A coincidono con RSSSF sul punteggio di tutte le 34 gare.
- Inter-Bologna: RSSSF e un archivio di tifosi datano 19/1/1958, Transfermarkt 12/1: usato il 19/1. Bologna-Inter: usato il 24/5 (Transfermarkt e inter.it; RSSSF mette la giornata al 25/5).
- Juventus-Bologna (3° posto): data 15/10/1958 (Transfermarkt), Wikipedia 4/11/1958. 3-3 dopo i supplementari (2-2 al 90'); l'esito ai rigori non è chiaro ("p: 4-4" su Wikipedia): non registrato.
- Date di quarti e semifinali delle altre squadre non riportate.
- Numerazione 1231-1273 ricavata a ritroso.

## 1958/59
- Formazioni da Transfermarkt (11 titolari per gara, nessun cambio; minuti a 90 per tutti, 120 per i supplementari). Transfermarkt non riporta i minuti dei gol (restano quelli di RSSSF/Wikipedia). Transfermarkt data Sampdoria-Bologna (33ª) 2/6/1959, mentre RSSSF riporta il 31/5 (data mantenuta). Presenze di controllo: Pascutti 33 (altre fonti: 31), Maschio 16 (15).
- Allenatore: Alfredo Foni (it.wikipedia, federossoblu, goal.com); worldfootball.net indica Ljubo Benčić per il 1958-59 e it.wikipedia lo elenca come allenatore insieme a Foni (direttore tecnico). Da chiarire il ruolo di ciascuno.
- Numerazione 1274-1309 ricavata a ritroso dal numero della prima gara 1959/60 (1310) e dall'ordine cronologico: non letta su bolognafc.it.
- Sampdoria-Bologna (33ª) giocata il 31/5/1959 (nota di RSSSF: la giornata è datata 2/6); Roma-Alessandria (14ª) assegnata a tavolino 0-2.
- Coppa Italia 1958-59: Bologna-Milan 3-2 il 10/5/1959 (marcatori dalla pagina del Milan su Wikipedia); Genoa-Bologna 2-1 il 14/6/1959 (it.wikipedia; marcatori Maccacaro, Pascutti, Barison da digilander/mikyegenny). Finale Juventus-Inter 4-1 (Wikipedia en e Juventus), mentre un riepilogo di RSSSF riporta 3-1: usato 4-1. Date degli altri ottavi e quarti non riportate.
- La Coppa Italia 1958 (giugno-novembre 1958, vinta dalla Lazio, con il Bologna eliminato in semifinale dalla Fiorentina) è stata assegnata alla stagione 1957/58, non inserita.
- Luigi Bodi: data di nascita non trovata. Humberto Maschio: 20/2/1933 (Commons, enciclopediadelcalcio; it.wikipedia riporta il 10/2).
- Giocatori nuovi: Maschio, Bodi (nato a Pola il 28/2/1934 per Transfermarkt), Vukas (1/5/1927), Pilmark (23/11/1925), Randon (23/11/1925 per Transfermarkt: stessa data di Pilmark, da ricontrollare), Palmieri (18/9/1938). Nuovo allenatore: Foni (Udine, 20/1/1911).

## 1959/60
- Formazioni da Transfermarkt (11 titolari per gara, nessun cambio; minuti a 90, 120 per i supplementari di Bologna-Lazio di Coppa Italia), comprese le due gare di Mitropa. Transfermarkt data Bologna-Vicenza 13/12/1959 (data originale del rinvio), mentre la gara fu recuperata il 1/1/1960 (data mantenuta).
- Numerazione 1310-1347 ricavata a ritroso dal numero della prima gara 1960/61 (1348) e dall'ordine cronologico, compreso il Mitropa 1960: non letta su bolognafc.it.
- Date: Bologna-Vicenza (11ª) giocata il 1/1/1960; Napoli-Genoa assegnata a tavolino 0-2. Genoa penalizzato di 18 punti: la classifica riporta i punti sul campo (18), RSSSF 0.
- Autoreti: Mialich (Bologna) nella 1ª e nella 18ª giornata (RSSSF indica «aut. Mialich» in entrambi i casi; laziostories conferma la 1ª), Beltrandi (Napoli) nella 14ª.
- Coppa Italia: ottavi con il Napoli 1-0 il 4/11/1959 (marcatore non noto; napolissimo.it lo segna con †); quarti con la Lazio 8/6/1960: 2-2 dopo 90' e 2-3 dopo i supplementari (marcatori da laziostories.com; Opta di bolognafc.it cita una data 7/4/1960 per il primo confronto Lazio-Bologna in Coppa Italia: non verificata). Espulsi laziali: Carradori e Carosi, non registrati. Venezia-SPAL degli ottavi: 2-1 per it.wikipedia, 1-0 per RSSSF. Atalanta-Juventus 2-2, qualificata la Juventus a sorteggio.
- Mitropa 1960: sfida con lo Hajduk Spalato il 3/7/1960 a Bologna (1-3) e il 10/7/1960 a Spalato (0-1) secondo it.wikipedia e hajduk.hr; RSSSF scrive «3 e 4 luglio». Minuti dei gol noti solo per la gara di andata (Papec 32' e 54', Cervellati 43', Šenauer 77'); marcatore del ritorno Ognjanović senza minuto. Non è stata inserita la Coppa dell'Amicizia, citata da it.wikipedia come competizione 'per Lega'.
- Giocatori nuovi: Pivatelli (Gino, 27/3/1933), Fascetti (Eugenio, 23/10/1938), Mialich (Giovanni, 17/2/1934); dalle formazioni di Transfermarkt anche Bonfada (8/4/1942), Rossini Mario (19/7/1942), Nardi Bruno (12/1/1939).

## 1960/61
- 23/12/2026, completate le 4 gare senza formazioni. Roma-Coppa Italia: Transfermarkt e Corriere dello Sport del 9/3/1961 (Transfermarkt data la gara al 25/1: errata). Lecco: Corriere dello Sport del 19/9/1960 (90' sul 2-2; secondo gol del Lecco di Bonacchi, Transfermarkt indica Cardarelli). Kladno: Corriere dello Sport del 2/11 e 16/11/1961.
- Minuto ignoto, assunto l'intervallo: Demarco per Campana (Lecco) e Rado per Santarelli (ritorno col Kladno).
- Kladno andata: il giornale dà 1-0 per il Bologna all'intervallo, in contrasto con i minuti registrati (Kadraba 12', Demarco 76', Renna 85'): da verificare.
- Kladno ritorno: gol di Rossini al 65' (giornale e Transfermarkt), non di Franzini 70'.
- Numerazione ufficiale da bolognafc.it (1348-1383 e Mitropa 1384-1386, 1399, 1401, 1419, 1423).
- Udinese-Bologna (11ª): 4/1/1961 per bolognafc.it e historical-lineups; RSSSF indica il 18/1/1961. SPAL-Bologna (24ª): 19/3/1961 (historical-lineups scrive 12/3).
- Bologna-Atalanta (9ª): RSSSF cita quattro gol del Bologna ma il risultato è 3-1: il primo gol è un'autorete di Santarelli.
- Allenatore Federico Allasio per campionato e Coppa Italia; per le tre gare del girone Mitropa (giugno-luglio 1961) attribuito a Bernardini senza verifica.
- Coppa Italia: Bologna-Lecco 4-2 dopo i supplementari (2-2 al 90'); Roma-Bologna 3-0 (8/3/1961).
- Mitropa 1961: tabelle dei gironi da Wikipedia (en); RSSSF riporta Sampdoria-Spartak Stalingrad 1-1 (Sampdoria 2 punti, Spartak 1). Il Kladno risulta qualificato con 3 punti mentre Austria Vienna e ČH Bratislava ne hanno 4: da verificare la regola di qualificazione o le tabelle. Marcatori Stalingrad-Bologna: Demarco e Veronesi 2 (bolognafc.it), Wikipedia cita solo «Gualtieri». Minuti dei gol noti solo per semifinale e finale; formazioni inserite solo per la semifinale.
- Espulsioni (Perani, Cervellati, Pascutti) senza minuto. Quarti e semifinali di Coppa Italia senza date.
- Giocatori nuovi: Giorcelli, Rota, Cappa, Greco (Fedele), Burelli, Campana (Sergio), Bonafin; allenatore nuovo: Allasio.

## 1961/62
- Numerazione ufficiale da bolognafc.it (1387-1425, Mitropa 1426-1433, 1437, 1441; 1399, 1401, 1419, 1423 appartengono alla Mitropa 1961 in 1960/61). Udinese-Bologna (34ª): 15/4/1962.
- Date partite recuperate: Bologna-Lecco 17/1/1962 (historical-lineups: 31/12/1961), Bologna-Fiorentina 10/9/1961 (historical-lineups la data come 3/9).
- Espulsioni di Vinicio (23ª) e Franzini (28ª) senza minuto. Inter-Bologna 4-6: elenco dei marcatori nerazzurri da ricontrollare.
- Coppa Italia: Bologna-Catanzaro 1-1, rigori 6-7: il Corriere dello Sport del 16/10/1961 elenca i tiri (6-7) e titola 7-8 contando anche il gol (il 7-8 di bolognafc.it e RSSSF è il totale). Vinicio esce infortunato al 60' senza sostituzione: nei minuti è contato per l'intera gara.
- Coppa Mitropa 1962, dal Corriere dello Sport: formazioni di Bologna-Slovan (28/5) e Bologna-Dinamo Zagabria (2/7). Nell'andata a Zagabria il gol del Bologna è di Renna (25/6), non di Nielsen. Mancano le formazioni di Slovan-Bologna e Dinamo-Bologna (solo brevi cronache il 4/6 e il 25/6). Per Slovan-Bologna il giornale indica il primo gol al 47' e Nielsen al 63' (nel file 49' e 62').
- Mitropa 1962: gironi e semifinali da RSSSF e de.wikipedia (che discordano sui campi di alcune gare dei gironi); date delle semifinali Atalanta-Vasas non note. Associata alla stagione 1961/62 per scelta del progetto (finali a settembre-ottobre 1962).
- Giocatori nuovi: Vinicio (Luis de Menezes, 28/2/1932, Brasile), Cervellati (Cesarino, 15/2/1930), Taverna (Bruno, 9/9/1941), Veronesi (Claudio, 5/7/1943).

## 1962/63
- Numerazione bolognafc.it (1436-1473) ricavata a ritroso dall'ordine cronologico, senza leggere la pagina della stagione.
- Serie A: nell'estrazione di RSSSF risultava Napoli-Palermo 3-0; corretto in 3-1 per far coincidere gol fatti e subiti di Napoli e Palermo con la classifica ufficiale. Da verificare.
- Venezia-Milan 0-2 (18ª) e Napoli-Modena 0-2 (31ª) sono assegnate a tavolino; Bologna-Genoa (17ª) giocata lunedì 14/1/1963.
- Inter-Bologna (30ª): 21/4/1963 per RSSSF, 28/4 per historical-lineups (stessa data di Bologna-Fiorentina, quindi probabile errore). Napoli-Bologna (32ª) giocata a Bari.
- Espulsioni di Capra (1ª e 31ª), Lorenzini (16ª) e Tumburus (17ª): da RSSSF e historical-lineups, senza minuto; la 16ª e la 17ª risultano in un solo elenco.
- Gol del Bologna a Inter e Fiorentina: autoreti avversarie (Zaglio, Rimbaldo), da RSSSF; il testo di RSSSF per Zaglio è ambiguo.
- Coppa Italia: Sambenedettese-Bologna 9/9/1962 (formazione e rigore di Perani dal Corriere dello Sport del 10/9); Bologna-Torino (3° turno) data indicativa 5/12/1962 (RSSSF indica 5-9 dicembre); rigori 5-6 per RSSSF, 3-4 per Wikipedia. Per Bologna-Torino marcatori e formazione del Bologna non trovati.
- Coppa Mitropa 1963: date 29/5 e 5/6/1963 (RSSSF indica solo i turni); ritorno a Bologna dedotto dall'ordine dei risultati. Marcatori e formazioni non trovati. La Mitropa 1962 (finale persa col Vasas) appartiene alla stagione 1961/62, non ancora inserita.
- Giocatori nuovi: Santarelli, Cimpiel, F. Marini (date di nascita da historical-lineups).

## 1963/64
- Numerazione bolognafc.it (1474-1516) ricavata a ritroso dall'ordine cronologico, senza leggere la pagina della stagione.
- Serie A: nell'estrazione di RSSSF risultavano Messina-Vicenza 0-2 e Bari-Genoa 1-2; corretti in 2-0 e 0-2 per far coincidere la classifica con quella ufficiale (Wikipedia, Tuttomercatoweb). Da verificare Bari-Genoa.
- 9ª giornata (Bologna-Roma 4-0): 19/1/1964 per RSSSF e historical-lineups (recupero), 3/11/1963 per Wikipedia.
- Bologna-SPAL (25ª, 15/3/1964): historical-lineups riporta 14 aprile (probabile errore).
- Spareggio scudetto 7/6/1964: gol del vantaggio come autorete di Facchetti (75') per RSSSF; secondo it.wikipedia fu una punizione di Fogli deviata. Squadre, formazione da historical-lineups.
- Coppa Italia: Udinese-Bologna 8/9/1963 (Wikipedia) o 9/9 (RSSSF); Verona-Bologna 13/11/1963 (0-1 dopo i supplementari, autorete di Peretta) e Juventus-Bologna 10/6/1964 (Transfermarkt indica l'11); campi e date delle sfide non del Bologna non verificati; formazioni di Udinese-Bologna e Verona-Bologna non trovate (l'emeroteca del CONI non ha il 1963).
- Bologna-SPAL 13/5/1964: il Corriere dello Sport indica Nielsen al 9' e Perani al 12' (nel file 8' e 11').
- Trombetta (Bologna-OFK Belgrado 17/6/1964): solo il cognome dal Corriere dello Sport; nome, data e luogo di nascita da trovare, nazionalità e ruolo presunti.
- Coppa Mitropa 1964: date 18/6, 20/6, 24/6 (alcune fonti 27/6) e 1/7; marcatori noti solo in parte (Pantani, Corradi, autoreti di Tentorio nella semifinale di andata), senza formazioni; giocatori non inseriti.
- Giocatori nuovi: Lorenzini, Demarco, Franzini, Renna (date di nascita da historical-lineups; nazionalità di Demarco da Wikipedia).

## 1964/65
- Numerazione bolognafc.it (1517-1554) ricavata dall'ordine cronologico, senza leggere la pagina della stagione.
- Coppa dei Campioni, primo turno con l'Anderlecht: spareggio a Barcellona il 14/10/1964 (0-0 dopo i supplementari, qualificazione per sorteggio); squadra di casa indicata: Anderlecht. Formazioni di gare europee e Coppa Italia da Transfermarkt (Anderlecht 7/10/1964 compresa).
- Coppa Italia, Bologna-Juventus 0-0 ai quarti (16/4/1965): rigori 4-5, rigoristi e marcatori non rilevati.
- Espulsioni di Pascutti (Milan-Bologna), Maraschi (Bologna-Torino) e Nielsen (Catania-Bologna) senza minuto.
- Tabellone Coppa dei Campioni: campo e date delle sfide non del Bologna dedotti dall'ordine della fonte (RSSSF), non verificati.
- Giocatori nuovi: Capra, Maraschi, Corradi, Bui (date di nascita da historical-lineups); allenatore Bernardini (data e luogo di nascita da fonti generali).

## 1965/66
- Numerazione bolognafc.it (1555-1589) ricavata dall'ordine cronologico, senza leggere la pagina della stagione.
- Bologna-Cagliari (1ª giornata): 5/9/1965 per RSSSF e historical-lineups, 6/9/1965 per Transfermarkt.
- Cagliari-Bologna (18ª giornata, 23/1/1966): campo del Bologna secondo RSSSF; nel database è registrata come trasferta.
- Coppa Italia, Modena-Bologna 0-1 (29/8/1965): marcatore e minuto del gol non trovati.
- Espulsioni di Tumburus (2), Bulgarelli, Haller e Turra senza minuto. Nessuna formazione per la gara di Coppa Italia.
- Firenze (27ª giornata): Spalazzi per Negri al 35'; il file Excel dà 55 minuti a Spalazzi (differenza di 1 minuto).
- Giocatori nuovi: Negri, Micelli, Pavinato, Fara (date di nascita da historical-lineups).

## 1966/67
- Numerazione bolognafc.it (1590-1632) ricavata dall'ordine cronologico, senza leggere la pagina della stagione.
- Vicenza-Bologna (34ª giornata): 1/6/1967 secondo Transfermarkt; historical-lineups chiude le giornate al 28/5.
- Bologna-Fiorentina (9ª giornata): Brugnera 7' e autorete di Brizi 28' (Transfermarkt); il PDF historical-lineups li attribuisce in modo poco chiaro.
- Coppa Italia, quarti con la Juventus 1-1 (rigori 4-5, 4/6/1967): sequenza dei rigori non nota; non è chiaro se siano stati giocati i supplementari.
- Coppa delle Fiere, quarti col Leeds: ritorno 0-1 (Giles su rigore al 9') con supplementari e sorteggio secondo Wikipedia.
- Espulsioni di Bulgarelli (12ª) e Fogli (32ª) senza minuto. Nessuna formazione per le 9 gare di coppa.
- Giocatori nuovi: Rado, Muccini, Nielsen, Paganini, Galli (date di nascita da historical-lineups).

## 1967/68
- Allenatori (Transfermarkt per singola gara): Carniglia fino al 31/12/1967 e nelle coppe fino al 13/12/1967; Cervellati in campionato dalla 14ª giornata; Viani nelle coppe dal 17/1/1968. federossoblu.com: Viani da gennaio, Cervellati da giugno.
- Numerazione bolognafc.it (1633-1680) ricavata dall'ordine cronologico: la pagina storico-stagione/1967-68 non era leggibile.
- Bologna-Fiorentina (6ª giornata): in casa secondo RSSSF e Transfermarkt, in trasferta secondo historical-lineups.
- Coppa Italia, quarti Reggina-Bologna: Wikipedia riporta 0-2 a tavolino all'andata, Transfermarkt il 2-3 giocato.
- Girone finale Coppa Italia: Bologna 7 gol fatti e 13 subiti dai risultati, 6 e 12 su Wikipedia.
- Coppa delle Fiere: Dundee-DWS (punteggi parziali incoerenti con il totale 4-2).
- Espulsioni di Fogli, Haller e Ardizzon senza minuto. Nessuna formazione per le 18 gare di coppa.
- Classifica: Bologna e Inter a pari punti (33), 5° ex aequo secondo RSSSF; qui Bologna 6°.

## 1968/69
- Verona-Bologna (18ª giornata): 16/2/1969 secondo Transfermarkt, worldfootball e footballdatabase; bolognafc.it e historical-lineups.com indicano il 15/2 (usato il 16/2).
- Coppa delle Fiere, andata col Basilea: quarto gol del Bologna al 68' di Pascutti (Transfermarkt), Savoldi secondo bolognafc.it (usato Transfermarkt).
- Allenatore: Cervellati fino alla 15ª giornata, Pugliese dalla 16ª (Transfermarkt); per la Coppa delle Alpi 1969 (non su Transfermarkt) assunto Pugliese.
- Coppa delle Alpi: formazioni e minuti di Zurigo, Alemannia (24/6) e Basilea dal Corriere dello Sport; Losanna (14/6) e Bayern Hof (21/6) senza formazioni né minuti (il giornale non usciva la domenica e il lunedì dà solo i risultati); autorete di Vavassori a Losanna; marcatori di Zurigo-Bologna 0-3 da bolognafc.it (Savoldi 2, Scala); Alemannia-Bologna 24/6 (bolognafc.it) o 25/6 (RSSSF, Wikipedia); finale: Hauser, Kiefer, Sundermann (RSSSF).
- Espulsione di Ardizzon (2ª giornata): minuto non noto. Nessuna formazione per le 12 gare non di campionato.
- Atalanta-Roma (14ª) e Palermo-Napoli (22ª) assegnate 0-2 a tavolino: motivo non verificato.

## 1969/70
- Coppa Italia, andata dei quarti con la Juventus: bolognafc.it e RSSSF danno il 14/1/1970, Transfermarkt il 31/12/1969 (usata la prima).
- Gol di Muiesan contro la Fiorentina (8ª giornata): 76' (Transfermarkt, historical-lineups) o 75' (RSSSF); usato il 76'.
- historical-lineups.com riporta «N. Scala» alla 22ª e 24ª giornata: interpretato come Augusto Scala (unico Scala in rosa).
- Espulsioni di Bulgarelli (2ª), Cresci (17ª) e Muiesan (25ª): minuti non noti (Transfermarkt non li riporta in modo leggibile); registrate senza minuto e senza riduzione dei minuti giocati.
- Nessuna formazione per le 12 gare di Coppa Italia (solo risultato e marcatori); sedi degli spareggi e del girone finale da Transfermarkt/bolognafc.it.
- Formazioni delle gare con la Juventus da Transfermarkt. L'andata è del 14/1/1970: rinviata il 31/12 (L'Unità del 2/1), anche se Transfermarkt la data 31/12.

## 1970/71
- Coppa delle Coppe, ritorno col Vorwärts Berlino: bolognafc.it indica il 30/9/1970, Transfermarkt il 23/9 (usata la data di bolognafc.it).
- Coppa Italia, Vicenza-Bologna 1-3: bolognafc.it la scrive come gara in casa, Transfermarkt e RSSSF in trasferta (usata la trasferta).
- Bologna-Sampdoria (7ª giornata): cambio Vastola-Pace al 46' (historical-lineups) o al 64' (Transfermarkt); usato il 46'.
- Gare col Manchester City e Coppa Anglo-Italiana (girone): minuti dei gol non noti; nessuna formazione per le 12 gare non di campionato.
- Napoli-Milan (10ª giornata) assegnata 0-2 a tavolino: motivo non verificato.
- Formazioni di Manchester City (2) e Coppa Anglo-Italiana dal Corriere dello Sport (emeroteca CONI); finale col Blackpool da it.wikipedia (che cita La Stampa del 13/6/1971).
- Swindon-Bologna 26/5: il primo gol del Bologna è di Rizzo per Corriere e Wikipedia (nel file era Pace); il secondo di Prini all'82' (Wikipedia 86').
- Huddersfield-Bologna 29/5: formazione non trovata (Corriere, L'Unità); minuti di Savoldi, Bulgarelli e Smith da Wikipedia, quello di Cherry (62') da La Stampa del 30/5/1971, che non dà la formazione.

## 1971/72
- Allenatori: Edmondo Fabbri fino a Bologna-Mantova del 13/2/1972, Cesarino Cervellati da Vicenza-Bologna del 20/2/1972 (historical-lineups.com: «from 20 February 1972»; Oronzo Pugliese collaboratore). Transfermarkt indica «Pesaola» per Bologna-Lazio del 1/7/1972 (ultima gara di Coppa Italia): usato Cervellati. Nuovo allenatore nel database: Edmondo Fabbri (nato il 16/11/1921 secondo historical-lineups.com; non va confuso con Giovan Battista Fabbri, 1986/87).
- Serie A: formazioni iniziali da historical-lineups.com, cambi e marcatori da Transfermarkt; i due insiemi coincidono su tutte le 30 partite. Bologna-Atalanta (7/5/1972, 66'): Transfermarkt «ribattuta dopo rigore», bolognafc.it «rigore»: registrato come rigore.
- Roma-Bologna (26/12/1971): Transfermarkt riporta due gialli (Roversi, Prini) a 121', minuto non valido; i gialli non sono registrati per l'epoca.
- Coppa Italia e Coppa UEFA: 14 partite solo seed (nessuna formazione trovata): quattro del girone 5, sei del girone B della seconda fase e quattro di Coppa UEFA; marcatori e minuti da Transfermarkt, numerazione e date da bolognafc.it. A Željezničar-Bologna (20/10/1971) il rigore avversario è di Bukal per Transfermarkt, «Burak» per bolognafc.it: usato Bukal.
- Date: usate quelle di bolognafc.it. Lazio-Bologna di Coppa Italia: 14/6/1972 (bolognafc.it), 11/6 per Transfermarkt e RSSSF. Verona-Bologna del 20/12/1971 recuperata (giornata 10).
- Autoreti a favore del Bologna: Stefanello (Reggiana-Bologna, 87'), Ceccarelli (Cesena-Bologna, 84') e Niccolai (Bologna-Cagliari, 50').
- Classifica calcolata dai 240 risultati di RSSSF: coincide con la tabella finale di RSSSF/Wikipedia (Milan secondo sul Torino a pari punti, Napoli ottavo sulla Sampdoria: ordine delle fonti). Capocannoniere: Boninsegna 22 (Savoldi 11).
- Rizzo F.: nascita 30/3/1943 (Transfermarkt), 30/5/1943 per national-football-teams.com.
- Coppa Italia 1971/72: gironi del primo turno da Wikipedia (en); la finale del 5/7/1972 (Milan-Napoli 2-0) da RSSSF.
- Lazio-Bologna di Coppa Italia: formazione da Transfermarkt, che la data 11/6/1972 (nel file 14/6).

## 1972/73
- Allenatore: Pesaola per tutta la stagione (Transfermarkt; la pagina di Cagliari-Bologna cita Fabbri come allenatore del Cagliari).
- Serie A: formazioni iniziali da historical-lineups.com, cambi e marcatori da Transfermarkt. Unica discordanza: Milan-Bologna (13/5/1973), historical-lineups indica l'uscita di Novellini al 63', Transfermarkt quella di Roversi: usato Transfermarkt. Atalanta-Bologna (18/3/1973): Transfermarkt non riporta il gol (Pellizzaro per bolognafc.it), minuto ignoto. Giornata 1: gol di Anastasi al 70' per Transfermarkt, 80' per RSSSF.
- Coppa Italia: formazioni da L'Unità solo per Bologna-Bari, Fiorentina-Bologna (OCR incerto: Adani letto come Antonioli), Inter-Bologna del 27/5 e Bologna-Juventus del 3/6. In Bologna-Juventus L'Unità fa entrare Liguori per Perani, Transfermarkt per Novellini (usato Transfermarkt, coerente con i minuti Excel): Liguori resta 21 minuti nel nostro dato contro 66 nel file Excel (unica differenza in minutes_diff.csv). Fiorentina-Bologna: secondo gol di Savoldi, De Sisti 17' e Clerici 53' come Transfermarkt; L'Unità dà Savoldi 28' (primo tempo) contro 38'.
- 16 partite solo seed (nessuna formazione trovata): Monza, Cesena (girone 5), Reggiana x2, Inter 20/6, Juventus 24/6 (girone A), quattro di Coppa Mitropa (da L'Unità del 26/10/1972 p.12 si legge una formazione con OCR troppo incerto per Bologna-Dinamo Zagabria) e sei di Coppa Anglo-Italiana (assenti da Transfermarkt; marcatori da bolognafc.it senza minuti). Pagine dedicate: Coppa Mitropa (RSSSF: gironi A e B e finale Čelik Zenica-Tatabánya 1-2, 2-1) e Coppa Anglo-Italiana (Wikipedia: quattro gironi; tabellone di semifinali e finale da Wikipedia, RSSSF, Crystal Palace 'A Complete Record' e L'Unità; mancano i risultati delle gare dei gironi tra le altre squadre; Bologna e Torino a pari punti nel girone italiano 2, Bologna qualificato come da bolognafc.it).
- Date: usate quelle di bolognafc.it. Transfermarkt e RSSSF: Ternana-Bologna 20/10 (bolognafc.it e historical-lineups 29/10), Inter-Bologna di coppa 26/5 (27/5), Bologna-Reggiana 17/6 (13/6).
- Autoreti: Bulgarelli (Fiorentina-Bologna 59') e Fedele (Bologna-Dinamo Zagabria 52') a favore dell'avversario; Peccenini (Roma), Vavassori (Napoli), Zignoli (Milan) e Zoff (Juventus, coppa) a favore del Bologna.
- Finale di Coppa Italia 1/7/1973: rigori 5-2 per Wikipedia; RSSSF e il sito del Milan indicano 6-3 (somma con l'1-1).
- Classifica calcolata dai 240 risultati di RSSSF e coincide con la tabella finale; Roma-Inter (17/12/1972) 0-2 a tavolino. Capocannoniere: Savoldi, Pulici e Rivera 17 (Savoldi 17 nei nostri dati).
- Bologna-Dinamo Zagabria 25/10/1972: L'Unità scrive «Lancini (Modenese al 17' e Landini al 60')», letto come due cambi a catena; il minuto 60 è poco leggibile. Modenese: solo il cognome (nome e nascita da trovare, ruolo presunto). Minuti dei gol lasciati quelli di Transfermarkt (L'Unità: 2', 52', 53', 66').
- Fiorentina-Bologna 17/5/1973: minuti dei cambi non dati da L'Unità; stimati Liguori per Perani al 46' e Sartori per Ghetti al 62' (dopo il gol del 60').
- Bologna-Oxford: data corretta dal 7/3 al 21/2/1973 (L'Unità del 22/2, 11v11.com); il numero progressivo non è stato cambiato.
- Bologna-Oxford: formazione da La Stampa del 22/2/1973 (p. 16).
- Ancora senza formazione: Dinamo (28/3), Newcastle, Blackpool, Fulham, Fiorentina (23/5). La Stampa dà solo poche righe per Newcastle (22/3, gol di Gibb al 21'; espulsi Lancini e McDonald a 2' dalla fine), Dinamo (29/3) e Blackpool (5/4, gol di Rafferty al 26'); per Fulham (3/5) e Fiorentina (23/5) non trovato il tabellino.

## 1973/74
- Allenatore: Pesaola per tutta la stagione (Transfermarkt, historical-lineups.com).
- Serie A: formazioni iniziali da historical-lineups.com e cambi (con minuto) da Transfermarkt; i due insiemi coincidono su tutte le 30 partite (marcatori e subentrati verificati). Transfermarkt per questa stagione non ha formazioni, solo gol, cambi e pochi cartellini; i gialli non sono registrati (a Lazio-Bologna, Bulgarelli, Mei, Ghetti e Vieri ammoniti, minuti ignoti; i minuti dei cartellini di quella gara su Transfermarkt sono errati).
- Coppa Italia, formazioni da L'Unità (archivio.unita.news; nomi OCR spesso storpiati, es. Kinibano per Rimbano): Genoa, Avellino, Reggiana, Atalanta (23/1), Inter (7/2 e 20/2), Milan (12/12 e 27/3, formazione del 27/3 con OCR incerto) e finale. Napoli-Bologna (30/9/1973): formazione da L'Unità del 1° ottobre 1973 (p. 6), con Caporale per Bulgarelli all'intervallo (infortunato) e Mei per Cresci (cambi a 46' e 78' da Transfermarkt; L'Unità non dà i minuti; i gol di Clerici e Juliano sono al 6' e 12' del secondo tempo, cioè 51' e 57', per L'Unità e al 52' e 67' per Transfermarkt: usato Transfermarkt). Non trovata la formazione di Bologna-Atalanta (1/5/1974; L'Unità del 2 maggio non esiste e quella del 3 ha solo i marcatori): `seed` con risultato e gol, senza minutaggio dei giocatori. Il cambio Caporale per Cresci in Bologna-Avellino è «dopo il terzo gol» per L'Unità: minuto stimato (89').
- Date: bolognafc.it indica Napoli-Bologna il 3 settembre 1973, ma L'Unità del 4 settembre la dà rinviata (colera a Napoli) e RSSSF la colloca il 30 settembre: usato 30/9 (Transfermarkt indica il 23/9). Le altre date di coppa sono quelle di bolognafc.it (Transfermarkt le ha diverse per le gare del girone: 23/8, 9/9, 16/9) e coincidono con L'Unità.
- Minuti dei gol: Transfermarkt, con queste differenze con L'Unità o altre fonti: Genoa (rigore di Corso 58' per Transfermarkt, 56' altrove), Milan-coppa del 12/12 (Savoldi 69' per Transfermarkt, 68' per L'Unità), Bologna-Milan di campionato (Massimelli 42', 41' per L'Unità), Bologna-Inter di coppa (Massimelli 43' per Transfermarkt, 42' per L'Unità; Ghetti 89' per Transfermarkt, 90' per L'Unità), cambio Mei per Caporale in Atalanta-Bologna (26' per Transfermarkt, 22' per L'Unità), cambio Perani per Bulgarelli in Inter-Bologna (53' per Transfermarkt, 46' per L'Unità).
- Autoreti: Roversi (Fiorentina-Bologna, 60') e Cresci (Milan-Bologna di coppa, 28') a favore dell'avversario; Oriali (Inter) a favore del Bologna in Inter-Bologna (76').
- Finale 23/5/1974 (Roma): rigori 5-4 per bolognafc.it, RSSSF, it.wikipedia, L'Unità e Il Fatto Quotidiano; la pagina inglese di Wikipedia indica 4-3 (e, in altre copie, 6-5), coerente con l'elenco dei tiratori (Bulgarelli, Savoldi, Novellini, Pecci a segno e Cresci parato per il Bologna; Vanello, Magistrelli, Barbana a segno, Vullo e Favalli errori per il Palermo) mentre il primo rigore di Bulgarelli fu ripetuto per un movimento del portiere Girardi. Le sequenze complete dei tiri (it.wikipedia, en.wikipedia, xoomer.virgilio.it/mikyegenny) portano a 4-3 (Bulgarelli, Cresci errore, Savoldi, Novellini, Pecci; Vanello, Magistrelli, Barbana, Vullo errore, Favalli errore): lasciato 5-4 dalle fonti del club e RSSSF, ordine dei tiri non registrato (`shootout_unknown`). Gol di Magistrelli al 32' (Transfermarkt, Wikipedia; 30' per L'Unità). Vieri espulso al 32' del secondo tempo (77') per proteste (L'Unità); Pecci per Rimbano al 76' (Transfermarkt, Wikipedia; 73' per L'Unità); Novellini per Gregori all'intervallo (Transfermarkt, Wikipedia). Arbitro Gonella (Wikipedia; altre copie Michelotti).
- Classifiche: Verona con 25 punti retrocesso in ultima posizione dopo il caso Verona-Napoli; Foggia con 6 punti di penalizzazione (caso Foggia-Milan); Sampdoria con 3 punti di penalizzazione dall'inizio. La classifica finale è calcolata dai 240 risultati di RSSSF e coincide con Wikipedia. Nel girone 3 di Coppa Italia il Verona ha 4 punti (1 vittoria e 2 pareggi) invece dei 3 indicati su Wikipedia.
- Capocannoniere di Serie A: Chinaglia 24; Savoldi 12 in campionato (en.wikipedia) e 10 in Coppa Italia, come dai nostri dati (it.wikipedia indica 14 + 10).

## 1974/75
- Numerazione 1942–1979 e totale di 38 partite (2 di Coppa delle Coppe, 30 di Serie A, 6 di Coppa Italia) verificati su bolognafc.it/storico-stagione/1974-75/ (stessi risultati, date e ordine).
- Allenatore: Pesaola per tutta la stagione (Transfermarkt, bolognafc.it non indica l'allenatore).
- Coppa delle Coppe, primo turno col Gwardia Varsavia: 2-1 per i polacchi a Varsavia (18 settembre 1974) e 2-1 per il Bologna il 2 ottobre, 3-3 complessivo, gol in trasferta pari (1 a 1) e rigori 3-5 (Wikipedia, bolognafc.it, terrikon.com, glieroidelcalcio.com); la partita di ritorno è registrata con 2-1 dopo 120' (nessun gol nei supplementari) e rigori. Minuti di Transfermarkt (Savoldi all'8' e al 43', Terlecki al 20'; per Wikipedia Savoldi al 16' e Terlecki al 25'; per il primo gol di Sroka su rigore Transfermarkt indica il 47', Wikipedia il 48'); Savoldi all'8' anche per glieroidelcalcio.com. Sequenza dei rigori non ricostruita (shootout_unknown): Wikipedia elenca Landini, Savoldi, Ghetti e Massimelli per il Bologna (3 a segno su 3-5) e glieroidelcalcio.com indica Battisodo come l'unico a non segnare, due indicazioni non conciliabili. Intestazioni delle partite di Transfermarkt poco chiare sull'esito dei rigori (non seguite).
- Formazioni, cambi e minuti dei gol da Transfermarkt. Nessun cartellino giallo registrato. Rigori: Savoldi a Bologna-Roma (40'), Bologna-Napoli (65'), Cagliari-Bologna (43') da Transfermarkt; a Cesena-Bologna (24') la sola fonte per il rigore è bolognafc.it. Maraschi (Sampdoria, 70'), Urban (Cesena, 50') e Bertarelli (Cesena, 51') su rigore.
- Espulsioni: Paris all'87' in Bologna-Juventus, Roversi al 45' in Bologna-Roma e Savoldi al 57' in Bologna-Ascoli; nel Napoli Orlandini (53') e Rampanti (89') a Bologna-Napoli (Transfermarkt).
- Autogol: Mayer (Varese) in Bologna-Varese, Wilson (Lazio) a Bologna-Lazio, Bellugi (a favore della Lazio) nella stessa partita, Dal Fiume (Varese) a Varese-Bologna, Cresci (a favore della Juventus) in Bologna-Juventus di Coppa Italia.
- Date: giornate 4 (4 novembre), 11 (23 dicembre) e 24 (31 marzo) giocate di lunedì per feste, come da Transfermarkt e bolognafc.it.
- Classifica: la tabella è quella di Wikipedia; V/N/P e gol di tutte le squadre coincidono con i risultati di Transfermarkt. Ascoli e Sampdoria a 24 punti: ordine per differenza reti (-13 contro -14). Savoldi 15 gol in campionato come da Wikipedia (secondo dietro Pulici, 18).
- Coppa Italia: il Bologna, detentore, è entrato nella seconda fase; girone B: Milan 9, Juventus 8, Inter 4, Bologna 3 (Wikipedia). Finale Fiorentina-Milan 3-2 (28 giugno 1975, Roma). In Inter-Bologna del 22 giugno il gol di Ferrara all'85' è di un subentrato (entrato al 46' per Trevisanello).
- Coppa delle Coppe 1974/75: tabellone completo da Wikipedia; date dei turni diversi dal primo approssimate (vedi nota della pagina). Avenir Beggen-Enosis non si giocò (ritiro dell'Enosis) e non compare nel tabellone.
## 1975/76
- Numerazione 1980–2013 e totale di 34 partite (30 di Serie A, 4 di coppa) verificati su bolognafc.it/storico-stagione/1975-76/ (stessi risultati, date e ordine). Giornate di coppa 1, 2, 3 e 5: il Bologna ha riposato il 14 settembre 1975 (RSSSF); il sito le numera 1-4.
- Allenatore: Pesaola per tutta la stagione (Transfermarkt, historical-lineups.com, worldfootball.net).
- Formazioni, cambi e minuti dei gol da Transfermarkt, confrontati con historical-lineups.com, RSSSF e L'Unità; coincidono, con queste eccezioni: Fiorentina-Bologna (Clerici al 76' per RSSSF e historical-lineups, 78' per Transfermarkt: usato 76'); Como-Bologna (il cambio Bertuzzo per Vanello al 53' è di Transfermarkt, historical-lineups indica Massimelli come uscito, ma Massimelli risulta espulso all'85'); Bologna-Cesena (gol di Cresci al 17' per Transfermarkt e RSSSF, 19' per L'Unità); Atalanta-Bologna di coppa (il gol dell'1-1 è di Palese al 53' per Transfermarkt, di Russo al 10' del secondo tempo, cioè 55', per L'Unità e bolognafc.it: usato Russo 55').
- Dati mancanti in Transfermarkt integrati: minuto del gol di Boninsegna in Bologna-Inter (81', da inter.it e statmuse) e del cambio Mastalli per Bertuzzo in Bologna-Lazio (46', historical-lineups).
- Espulsioni: Como-Bologna, Pozzato (Como) al 79' e Massimelli all'85' secondo Transfermarkt (L'Unità li dà entrambi al 24' del secondo tempo, cioè 69'); Bologna-Cesena, Cresci e Zuccheri (Cesena) all'87' secondo L'Unità (42' del secondo tempo; Transfermarkt indica il 90'); Perugia-Bologna, Bellugi (per proteste verso il guardalinee) e Curi (Perugia, doppia ammonizione) senza minuto noto (L'Unità del 5 aprile 1976, historical-lineups.com): il minutaggio di Bellugi non è ridotto. I cartellini gialli non sono registrati.
- Autogol: Brignani (Lazio) a Lazio-Bologna; Bertini (a favore del Bologna) e Roversi (a favore dell'Inter) in Inter-Bologna; Mancini (a favore della Juventus) in Bologna-Juventus; Facchetti (Inter) in Bologna-Inter.
- Date: Transfermarkt e bolognafc.it indicano Bologna-Roma il 4 gennaio 1976, Napoli-Bologna l'11 gennaio, Bologna-Lazio il 29 febbraio e Roma-Bologna il 18 aprile; alcune tabelle di RSSSF hanno date diverse di uno o due giorni (non seguite).
- Presenze e gol dei giocatori non sono confrontati con una tabella esterna (nessuna pagina di Wikipedia sulla stagione trovata): derivano dalle formazioni e dai cambi.
- Classifica: la tabella è quella di Wikipedia; V/N/P e gol di tutte le squadre coincidono con i risultati di Transfermarkt. Bologna e Cesena chiudono a 32 punti: l'ordine è per differenza reti (0 contro +4).
- Coppa Italia: girone 2 (Genoa 6, Como 6, Bologna 4, Atalanta 2, Modena 2); finale Napoli-Verona 4-0 (29 giugno 1976, Roma).
## 1976/77
- Numerazione 2014–2053 e totale di 40 partite verificati su bolognafc.it/storico-stagione/1976-77/. Date diverse da quelle del sito: Bologna-Rimini è del 12 settembre 1976 (RSSSF, Transfermarkt, L'Unità del 13 settembre), il sito indica il 2 settembre; SPAL-Bologna è del 9 giugno 1977 (RSSSF, Transfermarkt), il sito indica il 19 giugno. Per i numeri ho seguito l'ordine del sito (Milan-Bologna 2049, SPAL-Bologna 2050, anche se SPAL-Bologna è cronologicamente anteriore). Il sito chiama «girone 2» e «semifinale» i gironi che Wikipedia e RSSSF chiamano girone 6 della prima fase e girone A della seconda: qui seguo Wikipedia.
- Giornate di coppa: prima fase 1, 2, 4 e 5 (alla terza giornata, il 5 settembre, il Bologna riposava); seconda fase 1-6 in ordine di data.
- Allenatori: Giagnoni fino alla 12ª giornata e per la prima fase di coppa, Cervellati dalla 13ª (16 gennaio 1977, Bologna-Napoli) e per la seconda fase, secondo Transfermarkt e historical-lineups.com.
- Minuti dei gol da RSSSF (L'Unità differisce di 1'). Bologna-Lazio 1-0 della 18ª: autogol di Pighin; Milan-Bologna: autogol di Cereser (a favore del Milan) e di Bigon (a favore del Bologna). Genoa-Bologna: secondo gol di Chiodi all'84' secondo RSSSF, a «15' del s.t.» (60') secondo L'Unità (OCR dubbio).
- Minuti dei cambi trovati su L'Unità: Torino (Valmassoi per Cereser verso il 43', infortunio nel finale del primo tempo; il testo cita anche Paris), Catanzaro (Pozzato per Nanni al 46'), Genoa (Nanni per Pozzato al 75' circa), Perugia (Grop per Chiodi al 71'), Juventus (Vieri per Chiodi al 47'), Fiorentina (Massimelli per Valmassoi al 46'), Sampdoria (Nanni per Grop al 75'), Verona (Nanni per Pozzato al 46'), Milan (Pozzato per Paris al 74'), Lazio (Chiodi per Nanni, OCR: circa 65'), Genoa-Bologna (Valmassoi per Rampanti, 75'), Roma-Bologna (Malgioglio per Mancini all'81'); coppa: Avellino (Bellugi per Pozzato al 51', Vanello per Nanni all'80').
- Minuti dei cambi stimati (non trovati nelle cronache leggibili): Cesena-Bologna (Valmassoi per Roversi, 60'), Bologna-Inter (Grop per Massimelli, 60'), Bologna-Lazio (Chiodi per Rampanti, 60'), Bologna-Cesena (Clerici per Grop, 60'), Milan-Bologna (Mastalli per Chiodi, 70'), Bologna-Catanzaro (Grop per Mastalli, 60'), Inter-Bologna (Valmassoi per Pozzato, 70'), Bologna-Sampdoria (Pozzato per Chiodi, 70'), Roma-Bologna (Bellugi per Garuti, 60'); coppa: Brescia (Pozzato per Nanni, 60'), Rimini (Pozzato per Rampanti, 60'; Fiorini per Nanni, 75'), SPAL 1/6 (Grop per Clerici, 70'), SPAL 9/6 (Pozzato per Massimelli 60', Mastalli per Grop 70'), Milan 15/6 (Mastalli per Grop 60', Pozzato per Paris 70'), Napoli 22/6 (Paris per Massimelli 60'), Milan 26/6 (Soldati per Piazza 60', Balacich per Paris 70'), Napoli 29/6 (Piazza per Valmassoi 60', Cumani per Soldati 70'). In tutti questi casi le presenze sono corrette ma i minuti sono approssimati.
- Per Brescia-Bologna, Bologna-SPAL, SPAL-Bologna, Milan-Bologna 5-0, Bologna-Milan e Napoli-Bologna di coppa i minuti dei gol non sono noti (Transfermarkt non li riporta e L'Unità non è stata trovata): `goal_minutes_unknown`. Nel Rimini-coppa il gol di Nanni è messo al 56' (OCR incerto, «forse l'11' del s.t.»). Nel girone A la formazione del Bologna comprendeva molti giovani del vivaio (Piazza, Dozzi, Balacich, Soldati, Cumani): date di nascita da Transfermarkt, tranne Cumani (non trovata).
- Cartellini: nessun cartellino giallo è registrato; l'unico rosso (a Romano del Rimini nella gara di coppa del 12 settembre) è senza minuto sicuro.
- Il Napoli ha una penalizzazione di un punto in classifica (28 punti con 9 vittorie e 11 pareggi): da Wikipedia/tuttomercatoweb.
## 1977/78
- Numerazione 2054–2087 verificata su bolognafc.it/storico-stagione/1977-78/ (34 partite, stessi risultati e ordine). Il sito riporta Bologna-Foggia al 19/01/1978: è un refuso, la partita si è giocata il 19 febbraio 1978 (Transfermarkt, Unità, RSSSF).
- Minuti dei gol da RSSSF; L'Unità differisce di ±1' in alcuni casi (es. Bologna-Torino: Graziani 71' RSSSF, 78' Unità). Per Foggia-Bologna il gol di Gentile è all'83' secondo RSSSF, ma L'Unità non è chiara.
- Autogol del 30 ottobre 1977 (Verona-Bologna 1-1): RSSSF e sito del Bologna indicano Cereser, Transfermarkt e L'Unità Bellugi (usato qui).
- Minuti dei cambi stimati o incerti: Juventus-Bologna (Nanni per Garuti, «33'» senza indicare il tempo: messo 78'), Roma-Bologna (Mastalli per Garuti «dal 10'»: messo 55'), Bologna-Napoli (Valmassoi per Cresci: minuto non trovato, messo 70'), Lazio-Bologna (Mastalli per De Ponti: minuto illeggibile, messo 70'). Bologna-Verona: Mastalli per Nanni 57' (statmuse indica 56'). Bologna-Inter: Mastalli per Massimelli al 28', da OCR.
- Cartellini: espulsione di Cresci a Bologna-Roma all'89' e di De Ponti a Vicenza-Bologna «nel finale» (minuto non noto: il minutaggio non viene ridotto); espulsione di Buriani (Milan) al 67' a Milan-Bologna. I cartellini gialli non sono registrati (fonti non affidabili).
- Coppa Italia, Bologna-Varese 1-1 del 31 agosto 1977: formazione e cambi da Transfermarkt, minuti dei gol (22', 72') da La Stampa del 1/9/1977 (p. 14). Minuti dei cambi non noti: stimati Mastalli per Paris al 46' e Fiorini per Bellugi al 65'. Allenatore delle partite di Coppa: Cervellati (assunto, come per le prime cinque giornate di campionato). Giornate della coppa numerate 2-5 (il Bologna ha riposato alla prima), come nelle stagioni successive.
## 1978/79
- Numerazione 2088–2121 verificata su bolognafc.it/storico-stagione/1978-79/ (34 partite, stessi risultati e ordine; città: Roma-Bologna e Lazio-Bologna a Roma, Inter-Bologna a Milano). Date e giornate di Coppa Italia come su Wikipedia (giornate 2-5: alla prima il Bologna riposava; il sito del Bologna le numera 1-4).
- Allenatori: Pesaola (cup e 1ª-12ª giornata), Perani (13ª-19ª), Cervellati (20ª-30ª), da Transfermarkt e dalla pagina della Serie A su Wikipedia. La pagina del Bologna su Wikipedia indica invece il cambio Pesaola-Perani al 9 gennaio 1979, cioè dopo Torino-Bologna del 7 gennaio (13ª): per quella partita ho seguito Transfermarkt (Perani). L'Unità del 24 gennaio 1979 (archivio.unita.news) descrive Perani in crisi di credito e Pesaola «con nuovi amici»; non ho verificato altro.
- Transfermarkt non ha i cartellini gialli né gli assist (tranne «senza assist» a Bologna-Milan). Cartellini rossi, tutti al 90' (minuto non preciso): Morini (Juventus) a Bologna-Juventus, Roggi (Avellino) a Bologna-Avellino, Vincenzi nella sconfitta a Perugia, Mei (Atalanta) a Bologna-Atalanta, Manfredonia (Lazio) a Bologna-Lazio. Il rosso a Vincenzi non è riportato nella pagina di Wikipedia sulla stagione (che non elenca i cartellini): da verificare.
- Presenze e gol (Serie A e Coppa Italia) di tutti i giocatori coincidono con la tabella di Wikipedia; Garuti (10 presenze in campionato, 3 in Coppa) non compare in quella tabella ma risulta nelle formazioni di Transfermarkt e nella cronaca delle partite. Autogol: Galli (Vicenza) nel 5-2 e Rosi (Vicenza) nel 2-2.
- Date di nascita da statscrew.com (rosa 1978-79; per i giocatori già in archivio coincidono con Wikipedia); Mancini F. (17/7/1948, Città di Castello) e Nanni F. (11/5/1948, Pisa) da statscrew.com (scheda singola); Pesaola 28/7/1925 (Wikipedia). Michele Morra è nato in Argentina (San Fernando) e ho indicato nazionalità Italia.
- Classifica: la tabella è quella di Wikipedia; V/N/P e gol di tutte le squadre coincidono con i risultati di Transfermarkt. Bologna, Vicenza e Atalanta chiudono a 24 punti: l'ordine è per differenza reti (−7, −13, −13). Il grafico usa lo stesso ordine finale come criterio per i pari punti delle giornate intermedie.
- Coppa Italia: girone 2 (Lazio 6, Vicenza 5, Bari 4, Bologna 3, Pistoiese 2); quarti e semifinali con andata e ritorno; Palermo-Lazio ai rigori (5-4); finale Juventus-Palermo 2-1 ai supplementari. Vicenza è indicato come Lanerossi Vicenza su Wikipedia.

## 1979/80
- Numerazione 2122–2155 verificata su bolognafc.it/storico-stagione/1979-80/ (34 partite, stessi risultati e ordine). Nella pagina Roma-Bologna (30/9/1979) e Lazio-Bologna (5/4/1980) hanno come città Torino e Roma: ho usato Roma per entrambe (la gara con la Roma si è giocata all'Olimpico); la 17ª giornata Perugia-Bologna è datata 20 gennaio 1979 (refuso): 20 gennaio 1980. Bologna-Catanzaro: Transfermarkt e la pagina di Wikipedia riportano l'11 ottobre 1979, il sito del Bologna l'11 novembre (9ª giornata): ho usato l'11 novembre.
- Allenatore: Marino Perani per tutta la stagione (Wikipedia).
- Transfermarkt non ha i cartellini gialli (quelli di Roma-Bologna hanno un minuto non valido, ignorati). Cartellini rossi: Colomba contro la Fiorentina (90'), Mastropasqua a Pescara (90'), Spinozzi a Milano (90'): minuti non precisi, sono quelli indicati da Transfermarkt.
- Roma-Bologna (30/9/1979): Transfermarkt non riporta la formazione del Bologna. Ho ricostruito i titolari dalle presenze di Wikipedia (Zinetti, Mastropasqua, Bachlechner, Sali, Spinozzi, Paris, Castronaro, Dossena, Colomba, Albinelli, Savoldi; Chiarugi entra per Paris al 40'): le presenze di tutti i giocatori coincidono con la tabella, e la formazione è poi stata confermata da asromaultras.org (tabellino Roma-Bologna 1-2: Zinetti, Sali, Spinozzi, Bachlechner, Albinelli, Castronaro, Dossena, Paris dal 40' Chiarugi, Savoldi, Mastropasqua, Colomba; reti 10' s.t. Savoldi, 13' s.t. Pruzzo, 21' s.t. Chiarugi). Il sito del Bologna riporta Pruzzo con (B), probabile refuso: il gol di Pruzzo è della Roma.
- Gol: marcatori e minuti coincidono con Transfermarkt e con i tabellini di Wikipedia per le partite che li riportano. Gol e presenze di Serie A di tutti i giocatori coincidono con la tabella della pagina del Bologna 1979-1980 su Wikipedia (Savoldi 11, Mastropasqua 3, Chiarugi 3, Dossena 2, Zuccheri 1, Perego 1, più due autoreti avversarie).
- Date di nascita (Wikipedia): Savoldi 21/1/1947, Chiarugi 13/1/1947, Mastropasqua 13/7/1951, M. Rossi 9/8/1959, Albinelli 21/8/1961, Spinozzi 3/10/1953, Perego 23/1/1951, Castronaro 3/8/1952, Mastalli 31/10/1958, Fusini 1/1/1961, Petrini 29/3/1948, L. Rossi 15/1/1960 (centrocampista, l'unica presenza è in Coppa Italia: omonimia non verificata), allenatore Perani 27/10/1939. Aggiunte in un secondo momento da statscrew.com (rosa 1979-80, che per tutti gli altri giocatori coincide con Wikipedia): Marchini 12/6/1957, Claudio Perani 23/9/1962, Daniele Perani 19/9/1961, Mirko Fogli 2/9/1962, Belli 19/7/1961. Claudio e Daniele Perani sono figli dell'allenatore Marino Perani (Il Resto del Carlino); Mirko Fogli è figlio di Romano Fogli (La Nazione), allenatore del Bologna nel 1993 e già in archivio. Marino Perani e Romano Fogli hanno giocato nel Bologna negli anni Sessanta, prima del 1979/80: non sono nell'archivio come giocatori, quindi non c'è un collegamento tra le due schede.
- Classifica: la tabella è quella ufficiale di Wikipedia dopo il Totonero (Milan e Lazio retrocessi a tavolino); Bologna, Cagliari e Perugia a pari merito (30): ordine della tabella. V/N/P e gol di tutte le squadre coincidono con i risultati di Transfermarkt. Posizione alla 30ª giornata nel grafico: 7ª (ufficiale), mentre sul campo sarebbe stata l'8ª.
- Coppa Italia: girone 4 (Inter 8, SPAL 5, Bologna 4, Atalanta 2, Sambenedettese 1); giornate numerate 1-4 come sul sito del Bologna. SPAL è indicata come Ars et Labor su Transfermarkt. Quarti e semifinali con gol fuori casa; Ternana sul Napoli (2-2), Torino ai rigori su Lazio (4-3) e Juventus (4-2), finale Roma-Torino 0-0, rigori 3-2.

## 1980/81
- Numerazione 2156–2193 verificata su bolognafc.it/storico-stagione/1980-81/ (38 partite, stessi risultati). La pagina indica 28/03/1981 per la semifinale d'andata Bologna-Torino (2192), giocata il 28 maggio 1981 (Transfermarkt e Wikipedia): ho usato il 28 maggio. Fiorentina-Bologna: la pagina riporta il 19 aprile, Transfermarkt e Wikipedia il 26 aprile; ho usato il 26 aprile.
- Allenatore: Gigi Radice per tutta la stagione (Wikipedia).
- Transfermarkt non ha i cartellini gialli: nelle gare di Roma-Bologna e Avellino-Bologna ne indica alcuni con minuto non valido (121), ignorati. Cartellino rosso: Dossena a Como (75').
- Roma-Bologna 28/09/1980: l'elenco dei titolari di Transfermarkt ha una struttura diversa (33 nomi, solo cognomi per i primi); ho usato i primi undici, che coincidono con i titolari del Bologna.
- Semifinale di ritorno Torino-Bologna (3-2 dts): 90' sul 2-2, gol di Graziani al 98'; i minuti dei giocatori arrivano a 120.
- Coppa Italia, girone 5: giornate numerate 1-4 come sul sito del Bologna (il Bologna ha riposato in una giornata del girone; non verificato quale).
- Le presenze e i gol di Serie A di tutti i giocatori coincidono con la tabella della pagina del Bologna 1980-1981 su Wikipedia.
- Date di nascita (Wikipedia): Vullo 30/10/1953, Dossena 2/5/1958, Garritano 23/12/1955, Gamberini 10/10/1961, Enéas 18/3/1954 (Brasile). Paolo Gallo (1 presenza in campionato): 28/1/1962, da statscrew.com e matchendirect.fr (due fonti concordi). Radice era già in archivio.
- Classifica: la Juventus ha vinto con 44 punti; la tabella con la penalizzazione coincide con i risultati di Transfermarkt (V/N/P e gol di tutte le squadre). Brescia retrocesso per la classifica avulsa a pari punti (25) con Avellino, Ascoli, Udinese e Como.
- Coppa Italia: la Roma era detentrice ed è entrata ai quarti; finale 1-1 e 1-1 dts, Roma ai rigori 4-2 (Torino-Roma del 17 giugno).

## 1981/82
- Numerazione 2194–2227 verificata su bolognafc.it/storico-stagione/1981-82/ (34 partite, stessi risultati e ordine). La pagina indica 23 agosto anche per Bologna-Reggiana di Coppa Italia, giocata il 6 settembre 1981 (Transfermarkt e Wikipedia): ho usato il 6 settembre.
- Fiorentina-Bologna: Transfermarkt riporta l'11 aprile 1982, Wikipedia e il sito del Bologna il 18 aprile; ho usato il 18 aprile (26ª giornata, dopo Napoli-Bologna del 4 aprile).
- Allenatori: Burgnich fino alla 22ª giornata (Cesena-Bologna 4-1 del 14 marzo), Liguori dalla 23ª, dal 15 marzo 1982 (Wikipedia). Le quattro gare di Coppa Italia sono di Burgnich.
- Transfermarkt non ha i cartellini gialli del 1981/82. Cartellini rossi: Fiorini ad Ascoli (61') e, per gli avversari, Menichini (Ascoli, 61') e Piotti (Milan, 90').
- Juventus-Bologna (22/11/1981): la formazione dell'elenco dei titolari di Transfermarkt è sul campo, ricavata dal riquadro con i numeri di maglia (Baldini, Paris, Zinetti, Fabbri, Benedetti, Carrera, Mozzini, Neumann, Colomba, Mancini, Chiodi).
- Gol: tutti i marcatori e i minuti coincidono con la pagina di Wikipedia sulla stagione; Fabbri ha fatto un'autorete a Napoli (52') e un gol a Cesena (72').
- Le presenze e i gol di Serie A e di Coppa Italia di tutti i giocatori coincidono con la tabella di statistiche della pagina del Bologna 1981-1982 su Wikipedia.
- Date di nascita (Wikipedia): Mancini 27/11/1964, Mozzini 22/10/1951, Benedetti 20/1/1957, Baldini 3/10/1960, Zuccheri 2/10/1958, Chiorri 2/3/1959, Chiodi 26/12/1956, Neumann 14/11/1953, Cecilli 7/5/1960, Sali 11/6/1949, Carrera 25/1/1955, Tinti 2/3/1958. Allenatori: Burgnich 25/4/1939, Liguori 12/6/1946. Neumann è registrato con nazionalità Germania.
- Coppa Italia: Reggiana-Sampdoria ai rigori 3-5 (RSSSF e tabella dei quarti di Wikipedia; il tabellino della pagina riporta 4-3). Lazio-Reggiana assegnata 0-2 a tavolino (1-1 sul campo). Quarti, semifinali e finale con la regola dei gol fuori casa; le date dei turni sono quelle di Wikipedia.
- Classifica: Napoli e Inter (35) e Avellino, Torino e Cesena (27) e Cagliari e Genoa (25) a pari merito: l'ordine nelle tabelle è quello di Wikipedia (classifica avulsa). L'Inter (5ª) ha giocato la Coppa delle Coppe come vincitrice della Coppa Italia.

## 1982/83
- Numerazione 2228–2272 verificata su bolognafc.it/storico-stagione/1982-83/ (45 partite, stessi risultati e date; la pagina elenca le due gare con il Pisa fuori ordine, 2259 e 2263, ma sono in ordine di data).
- Allenatori: Magni 1ª-9ª, Carosi 10ª-23ª, Cervellati 24ª-38ª (pagina del Bologna 1982-1983 su Wikipedia: dal 9 novembre e dal 5 marzo). Le gare di Coppa Italia sono attribuite per data (ottavi a Cervellati).
- Transfermarkt non ha i cartellini gialli del 1982/83 e per cinque espulsioni del Bologna (Fabbri a Arezzo, Gibellini a Bari, Turone a Bergamo, Roselli a Catania, Frappampina a Lecce) non dà il minuto: il rosso c'è ma il minuto è vuoto, e i minuti giocati di quei giocatori arrivano al fischio finale (o fino al cambio). Il rosso di Fabbri con il Palermo è al 90'.
- Milan-Bologna (24/10/1982): Transfermarkt dà il primo gol di Jordan al 32', Wikipedia al 21'; ho usato Transfermarkt.
- Marco Marocchi e Giancarlo Marocchi: sono due giocatori diversi (centrocampisti); i due nomi sono distinti da Transfermarkt e dalla rosa di Wikipedia.
- Date di nascita mancanti per Martelli, Di Sarno, Marcomini, Treggia, Salice, Di Donato e Lippi Bruni (Transfermarkt non era raggiungibile al momento di raccogliere i dati anagrafici); le altre da Wikipedia.
- Classifica: Reggiana e Bologna (32) e Foggia e Bari (30) sono a pari merito; l'ordine nelle tabelle è quello di Wikipedia, e nella pagina il Bologna è 18º. Catania promosso dopo il triangolare con Cremonese e Como (45 punti, pari merito).
- Coppa Italia: Reggiana-Cagliari (18/08/1982, primo turno) assegnata 0-2 a tavolino; i risultati dei turni sono quelli di Wikipedia, che non indica il vincitore di Pisa-Bologna ma il Pisa è nei quarti (regola dei gol fuori casa).
## 1983/84
- Numerazione 2273–2313 verificata su bolognafc.it/storico-stagione/1983-84/ (41 partite, compresi i due turni di Coppa Italia Serie C). La pagina riporta alcuni risultati in trasferta con le squadre in ordine casa-trasferta (ad esempio Rondinella-Bologna 1-0 e Cosenza-Bologna 1-0), e ho usato i punteggi di Transfermarkt.
- Due gare di campionato (Bologna-Treviso 15/01/1984 e Treviso-Bologna 27/05/1984) e le due di Coppa Italia Serie C non hanno le formazioni: solo punteggio e marcatori da bolognafc.it, senza minuti (Wikipedia dà i minuti del solo ritorno con la Rondinella).
- Coppa Italia Serie C 1983/84: il sito del Bologna riporta il ritorno come «6 novembre 1983» e «3-1»; Wikipedia (pagina della competizione) dà 30 novembre 1983, 3-2 per la Rondinella e rigori 8-5 per la Rondinella (4-4 nel totale), come il sito per i rigori: ho seguito Wikipedia per data e punteggio, senza la sequenza dei tiratori. In precedenza avevo i rigori 5-3 (pagina del Bologna su Wikipedia): corretti. Tabellone completo da Wikipedia: nella pagina la casa del ritorno non è indicata, ho messo in casa la seconda squadra citata, come per le gare del Bologna. Reggina-Cosenza: il ritorno è 4-2 (Wikipedia aggiunge «dcr», ma 0-0 + 4-2 dà già 4-2 nel totale): preso come punteggio senza rigori. Le date dei turni sono quelle ufficiali; le singole gare dei turni successivi al primo non hanno date esatte.
- Marcatore Fida: ho assegnato il gol del ritorno di Coppa Italia Serie C a Fida M. (già presente nell'archivio, classe 1967), perché la fonte indica solo il cognome.
- Minuto mancante per un gol in otto partite (Transfermarkt non lo riporta o la gara non ha minuti): è segnato nel file con la nota goal_minutes_unknown.
- Bologna-Reggiana 23/10/1983 e Reggiana-Bologna 25/03/1984: formazioni, cambi e gol con minuto dal libro della stagione della Reggiana (tecnograf.biz, 83-84.pdf); nel testo «Parsi» è Paris e «Lo Gozzo» è Logozzo. Nessun cartellino. Nella seconda gara l'autogol di Zerpelloni (88') è quello a favore della Reggiana.
- Vicenza-Bologna (19/02/1984): sospesa per oggetti lanciati dagli spalti (colpito il portiere Bianchi), poi giocata 0-0 col portiere di riserva Maiani e assegnata al Bologna per 2-0 a tavolino (Wikipedia, nota della pagina della stagione). La partita ha la formazione di Transfermarkt ma nessun gol, e il controllo dei gol è disattivato per questa gara.
- Bologna-Fanfulla (29/01/1984): la sostituzione di Fabbri al 46' di Bologna-Fanfulla (29/01/1984) è attribuita da Transfermarkt a Graziano Lorusso, nato nel 1974 (già presente nell'archivio per il 1993/94): non può essere lui, e ho creato un giocatore a parte (Lorusso N.D.) da identificare.
- Gol assegnato a Frutti anziché a Paris nel 2º gol di Bologna-Prato 4-1 (25/09/1983) per accordo con il sito del Bologna.
- Bologna secondo a pari punti con il Parma (48) in base a Wikipedia; il sito del Bologna e Transfermarkt non specificano il criterio di spareggio (la differenza reti: Parma +27, Bologna +25). Allenatore: Cadè G. per tutta la stagione (federossoblu.com; nascita da Transfermarkt).
- Coppa Italia: classifiche dei gironi calcolate dai risultati di Transfermarkt e confrontate con RSSSF (girone 3 uguale); a pari punti ordine per differenza reti; date dei turni a eliminazione da Transfermarkt (solo prima gara di andata e di ritorno di ogni turno).
## 1984/85
- Numerazione 2314–2356 verificata su bolognafc.it/storico-stagione/1984-85/ (stesse 43 partite, stessi risultati; la pagina ha un'etichetta di giornata duplicata, R18, ma l'ordine per data è coerente con Transfermarkt).
- Pescara-Bologna (13/01/1985): la pagina del Bologna riporta 1-0 ma Transfermarkt e il marcatore (Roselli, Pescara) indicano 0-1 per il Bologna.
- Pisa-Bologna 2-2 (23/09/1984): Transfermarkt attribuisce il 2-1 del Pisa a un autogol di Logozzo, il sito del Bologna a Kieft; ho usato Kieft.
- Date: Campobasso-Bologna (giornata 9) il 13/11/1984 dal sito del Bologna, Transfermarkt riporta l'11/11.
- Bologna 9º con 36 punti (9 V, 18 N, 11 P, 25-31), a pari punti con altre quattro squadre; coincide con la classifica di Wikipedia. Il Padova (35 punti) è stato retrocesso d'ufficio.
- Allenatori: Santin P. fino alla quinta giornata e alla Coppa Italia, Pace B. dal 18/10/1984 (federossoblu.com; la data esatta del cambio panchina non è stata verificata sulle cronache). Date di nascita da Transfermarkt.
- Coppa Italia: classifiche dei gironi calcolate dai risultati di Transfermarkt e coincidenti con Wikipedia per il girone 2; ordine a pari punti per differenza reti; date dei turni a eliminazione da Transfermarkt (solo prima gara di andata e di ritorno di ogni turno).
- Cartellini: espulsioni segnalate da Transfermarkt come rosse; ammonizioni quasi assenti.
## 1985/86
- Numerazione 2357–2399 verificata su bolognafc.it/storico-stagione/1985-86/ (stesse 43 partite, stessi risultati e marcatori).
- Bologna 6º con 41 punti (15 V, 11 N, 12 P, 37-29): coincide con la classifica; i 380 risultati producono la classifica di Wikipedia prima della penalizzazione (Triestina -1).
- Coppa Italia: classifiche dei gironi calcolate dai risultati di Transfermarkt (due punti a vittoria; a parità di punti ordine per differenza reti, per Atalanta-Sampdoria-Lazio e Padova-Napoli-Lecce); quarto Torino-Sampdoria 3-4 come da Transfermarkt (Wikipedia: qualificazione assegnata alla Sampdoria per disordini dei tifosi durante i supplementari); date dei turni a eliminazione da Transfermarkt (solo prima gara di andata e di ritorno di ogni turno).
- Allenatore: Mazzone C. per tutta la stagione (it.wikipedia).
- Cartellini: espulsioni segnalate da Transfermarkt come rosse; seconde ammonizioni non distinguibili.
## 1986/87
- Numerazione 2400–2446 verificata su bolognafc.it/storico-stagione/1986-87/ (stesse 47 partite, stessi risultati e marcatori).
- Bologna 10º con 36 punti (10 V, 16 N, 12 P, 40-38): coincide con la classifica; i 380 risultati producono la classifica di Wikipedia prima delle penalizzazioni (Lazio -9, Cagliari -5, Triestina -4).
- Date: Bologna-Pescara (17ª) recuperata l'01/02/1987 secondo bolognafc.it (Transfermarkt 11/01); dalla 22ª giornata (Genoa-Bologna 01/03/1987) le date di bolognafc.it e it.wikipedia sono di una settimana dopo quelle di Transfermarkt: adottate le prime. Coppa Italia, ritorno dei quarti: 07/05/1987 (bolognafc.it; it.wikipedia 06/05).
- Omonimi: due «Paolo Rossi» nella rosa (525371 difensore 1960 = `rossi-paolo`, 579067 attaccante 1965 = `rossi-paolo-2`): abbinamento ID-data di nascita dedotto dall'ordine della rosa di Transfermarkt.
- Cartellini: 6 espulsioni del Bologna segnalate da Transfermarkt come rosse; seconde ammonizioni non distinguibili.
- Allenatori: Guerini V. fino al 12/04/1987 (28ª giornata), Fabbri G.B. dalla 29ª (it.wikipedia).
## 1987/88
- Numerazione 2447–2491 verificata su bolognafc.it/storico-stagione/1987-88/ (stesse 45 partite, stessi risultati).
- Serie B: Bologna primo con 51 punti (17 V, 17 N, 4 P, 62-37); i 380 risultati delle giornate producono la classifica di Wikipedia.
- Coppa Italia, 02/09/1987, SPAL-Bologna 1-1 (rigori 5-4): Transfermarkt riporta solo la formazione, senza cambi; marcatori Marocchi 17' e Paradiso 86' da bolognafc.it, RSSSF e it.wikipedia. Sequenza dei rigori non registrata per questa gara e per Messina-Bologna 1-1 (rigori 4-2) (`shootout_unknown`).
- Coppa Italia: date delle gare dei gironi di altre squadre e dei tabelloni ottavi/quarti/semifinali da Transfermarkt e Wikipedia; finale di ritorno il 18/05/1988 (Transfermarkt; Wikipedia riporta il 19/05).
- Allenatore: Maifredi L.; autogol: nessuno rilevato.
## 1988/89
- Numerazione 2492–2534 verificata su bolognafc.it/storico-stagione/1988-89/ (stesse 43 partite).
- Bologna 14º con 29 punti (8 V, 13 N, 13 P, 26-43): coincide con la classifica; i 306 risultati delle giornate producono la stessa classifica di Wikipedia.
- Formazione mancante: Coppa Mitropa, 08/12/1988, Bologna-Banik Ostrava 1-2 (Transfermarkt riporta solo 10 titolari del Bologna; cercata anche su l'Unità del 9/12/1988, it.wikipedia, fcb.cz, SoloBologna, bolognafc.it: nessuna dà gli undici). Registrata come «seed» con marcatori (Daněk rig. 15', Poli 79', Daněk 88') e cartellini senza minuto (espulsi Rubio e Stringara; ammoniti Luppi, De Marchi, Monza, Záleský, Škarabela, Nečas) da l'Unità. Discordanze: bolognafc.it dà Alessio come marcatore del Bologna, fcb.cz De Marchi all'83'; prevalgono Poli (Transfermarkt, l'Unità, it.wikipedia).
- Mitropa, finale d'andata a Ostrava: 16/11/1988 per Transfermarkt, bolognafc.it e de.wikipedia (usata); 12/11/1988 per fcb.cz e it.wikipedia. Semifinale d'andata: Kincses al 78' per Transfermarkt, al 68' per SoloBologna.
- Coppa Italia: date e luoghi delle gare dei gironi da Transfermarkt/bolognafc.it; per i quarti e le semifinali mancano le date. Seconda fase, quarti e semifinali da Wikipedia.
- Autogol assegnati manualmente: Demol (Juventus), Baresi (Milan), Albiero (Como); conteggio gol verificato su tutte le partite.
## 1989/90
- Numerazione 2535–2572 verificata su bolognafc.it/storico-stagione/1989-90/ (stesse 38 partite; il sito riporta Bologna-Verona al 9 novembre e Lecce-Bologna al 14 «marzo», Transfermarkt 19 novembre e 14 aprile: usate le date di Transfermarkt).
- Bologna 8º con 34 punti (9 V, 16 N, 9 P, 29-36): coincide con la classifica; tutti i 306 risultati delle giornate producono la stessa classifica.
- Formazioni complete per tutte le partite; cartellini parziali, molti senza minuto.
- Lazio-Bologna di Coppa Italia (30/08/1989): 0-0 nei 90 minuti, 1-2 ai supplementari.
- Coppa Italia: gironi e semifinali da en.wikipedia/RSSSF; date delle gare non del Bologna approssimate.

## 1990/91
- Numerazione 2573–2620 verificata su bolognafc.it/storico-stagione/1990-91/ (stesse 48 partite). Differenza: ritorno di Coppa UEFA con l'Admira Wacker, rigori 6-2 sul sito, 6-5 su Transfermarkt e Wikipedia (registrato 6-5, dettaglio dei rigori sconosciuto).
- Bologna 18º e retrocesso con 18 punti (4 V, 10 N, 20 P, 29-63): coincide con la classifica di Transfermarkt; tutti i 306 risultati delle giornate producono la stessa classifica.
- Formazioni complete per tutte le partite; alcuni cartellini senza minuto.
- Cartellini parziali, molti senza minuto.
- Autogol di avversari registrati come gol del Bologna e corretti: Presicci (Modena) in Coppa Italia 15/11/1990, Aleynikov, Nobile e Firicano in campionato.
- Coppa Italia (RSSSF e en.wikipedia) e Coppa UEFA (en.wikipedia): date approssimate per le gare non del Bologna; semifinali di Coppa Italia con date stimate.

## Coppe 1960/61-1973/74: formazioni da Transfermarkt
- 90 partite (quasi tutte di coppa) che erano `seed` (solo risultato e marcatori) sono ora `enriched` con titolari e cambi presi dal tabellino di Transfermarkt (box «Modulo» e «Sostituzioni», aperto dal Chrome dell'utente). I minuti dei cambi e dei gol non sono scritti in chiaro: sono letti dalla posizione dello sprite dell'orologio (convenzione già usata per il 2008/09); controllati su 20 gol di Serie A già noti (coincidono). Nessuna panchina: restano solo i subentrati. Per i minuti oltre il 90' lo sprite si ferma a 90 (Vorwärts Berlino-Bologna 30/9/1970: restano i minuti 106 e 112 delle fonti precedenti).
- Minuti giocati: titolari dal 1', subentrati dal minuto di ingresso (convenzione del progetto). Nessun cartellino registrato per le gare di coppa.
- Ancora `seed` in queste stagioni: 41 partite (Transfermarkt non le ha o ha titolari incompleti): Bologna-Lecco e Roma-Bologna di Coppa Italia 1960/61, due gare con il Kladno, Bologna-Catanzaro, due con lo Slovan Bratislava, quattro con la Dinamo Zagabria (due nel 1962, due nel 1972-73), Sambenedettese, Udinese, Verona, SPAL, Juventus (1964 e due nel 1970), OFK Belgrado 18/6/1964, cinque gare di Coppa delle Alpi 1969, Cesena 1970, due con il Manchester City, undici di Coppa Anglo-Italiana (1971 e 1973), Lazio 1972 e Reggiana 1973 di Coppa Italia. Dove Transfermarkt riporta i gol, i minuti sono stati inseriti nei marcatori già noti (o i marcatori creati se mancavano: Torino 5/12/1962, MTK, SPAL 1964, OFK Belgrado e Sparta 1964).
- Marcatori in conflitto con le fonti precedenti (tenuti quelli precedenti, senza minuto di Transfermarkt): Bologna-Kladno 15/11/1961 (Franzini 70' nelle fonti, Rossini 65' per Transfermarkt); Slovan Nitra-Bologna 14/3/1962 (Nielsen 43' e Perani rigore 55' nelle fonti, Demarco 43' e Nielsen 57' per Transfermarkt); Bologna-Honvéd 17/6/1962 (Demarco nelle fonti, Pascutti due volte per Transfermarkt); Bologna-Slovan Nitra 4/4/1962 (Pascutti 47' contro 46').
- Date: Transfermarkt data il ritorno Bologna-Vorwärts Berlino al 23/9/1970; usata la data delle fonti precedenti (30/9/1970), confermata dal risultato (1-1 ai supplementari).
- Cambio Perani in Bologna-Roma CI 22/9/1968 (66-70'): su Transfermarkt senza il giocatore uscito, ignorato. Cambi dei portieri e dei giocatori avversari ignorati.
- Giocatori nuovi (da Transfermarkt): Schlagowski Horst (1938), Ragonesi Renzo (1943), Nonino Lorenzo (1942), De Mecenas Francesco (1946), Pantani Mauro (1940), Vitali Alessandro (1945), Tonoli Alberto (1947), Aristei Luciano (1948), Barbana Giorgio (1949), Sabbadin Giorgio (1952), Montanari Maurizio (1953), Tremaglia Marco (1954); Macagni «N.N.» (nome e nascita non noti).
- La gara Bologna-Anderlecht del 7/10/1964 ha su Transfermarkt solo i cognomi (con i numeri di maglia): risolti sui giocatori dell'epoca.

## 1943/44
- Campionato Alta Italia: 14 partite `seed` senza formazioni. Marcatori del Bologna noti solo il 2/4 e il 28/5.
- Date semifinali: usate quelle di RSSSF e pagina del Cesena (7-28/5), la pagina it.wikipedia del Bologna riporta 9/4-14/5.
- Ritorno con i VV.F. La Spezia: non disputato (RSSSF 25/6 a Carpi; pagina del Bologna 18/6, data poi rinviata).
- Guacci: nome di battesimo non accertato.

## Date controllate sul Littoriale (25/12/2026, emeroteca CONI)
16 date controllate sul numero dell'epoca: 13 confermate, 3 corrette:
- Inter-Bologna 1-1: 04/11/1928 (era 05/11).
- Pro Patria-Bologna 3-3: 11/06/1933 (era 16/06).
- Bologna-Pro Vercelli 5-0: 12/05/1935 (era 13/05).
Bologna-Torino 1-1 (aprile 1928) non verificabile: nel catalogo il Littoriale parte da settembre 1928.
Il Corriere dello Sport sul CONI risulta consultabile solo in biblioteca (provati i numeri del 1946 e del 1964).

## Date controllate su l'Unità (25/12/2026, archivio.unita.news)
40 date certificate, di cui 5 corrette:
- Bari-Bologna 3-0: 06/01/1949 (era 05/01).
- Bologna-SPAL 2-1: 14/04/1964, recupero (era 15/03: partita rinviata).
- Bologna-Lazio 1-2: 30/03/1975 (era 31/03; confermata dalla presentazione del giorno).
- Bologna-Sambenedettese 3-1: 24/05/1987 (era 23/05).
- Banik Ostrava-Bologna 2-1: 12/11/1988 (era 16/11).
Napoli 10/02/1952 e Padova 02/03/1952 certificate sul programma del giorno (il numero del lunedì manca).
L'archivio parte dal 1946; L'Unità non uscì tra metà 2000 e marzo 2001.

## Date controllate su l'Unità, lettura delle pagine (25/12/2026, secondo passaggio)

- Confermate: Bologna-Vicenza 17/4/1948, Bologna-Udinese 1/5/1954 (la classifica del 3/5 la indica giocata di sabato), Udinese-Bologna 8/9/1963, Bologna-Sparta Praga 24/6/1964, Bologna-Pescara 17/4/2007 (dal programma del giorno stesso).
- Corretta: Spezia-Bologna giocata il 30/12/1994 (non il 31).
- Restano aperte 16 delle 22: nelle pagine controllate non si è trovata una cronaca che decida la data.

## Date controllate su l'Unità, terzo passaggio (25/12/2026)

- Confermate dal programma del giorno (non dalla cronaca): Kladno-Bologna 1/11/1961, Ternana-Bologna 15/9/2004.
- Verona-Bologna 2005: esclusa l'alternativa 8/9 (quel giorno il giornale presenta il turno con Bologna-Modena e Cremonese-Verona); il 4/10 non è ancora confermato dal giornale.
- Nella ricerca nel testo vanno tolti spazi e trattini: i nomi spezzati a fine riga ("Terna-na") altrimenti sfuggono.

## Date controllate con ricerche sul web (25/12/2026, a campione)

- Confermate con 3 fonti: Bologna-Verona 20/1/2001 (Transfermarkt, FBref, 11v11), Lecce-Bologna 27/1/2001 e Reggina-Bologna 3/3/2001 (sito, Transfermarkt, FBref), Verona-Bologna 4/10/2005 (sito, Transfermarkt, RSSSF).
- Indizi utili, non ancora sufficienti: Verona-Bologna 19/10/1913 (sito e hellastory.net); Brescia-Bologna 15/2/1914 (la tabella di it.wikipedia mette il 30/11 all'andata e il 15/2 al ritorno: la data diversa annotata era probabilmente una lettura errata).

## Ricerca per avversaria (25/12/2026)

- Fonti: Brizzi e Caliceti, "Alle origini del BFC" (cris.unibo.it; 20/3/1910, 5/2 e 26/2/1911, 23/11 e 30/11/1913); hellastory.net (date delle gare col Verona 1910-1914); lanerossivicenza.blogspot.com (5/3/1911).
- Discordanza: hellastory mette Verona-Bologna del 1911-12 il 22/1/1912 (noi e il sito: 21/1).
- Empoli-Bologna 1994 (due gare): pianetaempoli.it. Cesena-Bologna 20/2/1944: RSSSF, it.wikipedia e uomonelpallone.it.
- Bologna-Genoa 5/6/1927: fondazionegenoa.com (precedenti). Bologna-OFK 17/6/1964: RSSSF Mitropa 1964.
- Gare col Verona 19/2 e 12/3/1911, 10/12/1911, 19/10 e 28/12/1913: sito, it.wikipedia (Hellas) e hellastory.net. Nel primo controllo Wikipedia risultava mancante perché la squadra è indicata come Hellas.

## Secondo giro: archivio storico La Stampa (25/12/2026)

Confermate dal giornale del giorno dopo (archiviolastampa.it):
- 1911-02-12 Vicenza-Bologna (La Stampa 13/2/1911)
- 1921-01-06 Bologna-Nazionale Emilia (7/1/1921); 1921-01-09 Bologna-Mantova (10/1/1921); 1921-12-11 Bologna-Novara (12/12/1921, giocata a Modena)
- 1923-01-28 Bologna-Juventus (29/1/1923)
- 1927-01-06 Legnano-Bologna (7/1/1927)
- 1958-09-06 Milan-Bologna (7/9/1958)

Data corretta: Bologna-SPAL di Coppa Italia passa dal 14/6 al **17/6/1958** (sito Bologna, Wikipedia e Stampa Sera del 16/6, che la annuncia per il martedì). Transfermarkt riporta 14/6.

## Ricerca su Google partita per partita (25/12/2026, sera)

Confermate:
- 1913-14 (sito + Wikipedia + calcioantico.altervista.org, pagina "Campionati regionali veneti 1913-14"): 12/10 Petrarca-Bologna, 1/11 Vicenza-Bologna, 14/12 Bologna-Volontari, 21/12 Bologna-Petrarca, 4/1 Volontari-Bologna, 15/2 Brescia-Bologna, 22/2 Bologna-Udine (anche archivioudinese.com, letto solo nell'anteprima di Google), 8/3 Bologna-Vicenza
- 1926-11-11 Bologna-Casalecchio (Transfermarkt, Wikipedia Coppa Italia, zerozero)
- 1993-12-08 Montevarchi-Bologna (Wikipedia, La Nazione, pagina di storia dell'Aquila Montevarchi): il sito del Bologna dà 24/11, data dell'andata

Dubbi aperti:
- Udine-Bologna 7/12/1913: calcioantico dice "giocata l'1-3-1914"
- Modena-Bologna 14/3/1914: calcioantico dice 15/3 (domenica)
- Venezia-Bologna 16/11/1913 e Bologna-Venezia 18/1/1914: le intestazioni di calcioantico non coincidono (25/11 e 1/2)
- Bologna-Verona 21/4/1924: hellastory dà 20/1/1924 (verosimilmente data di calendario, quel giorno giocava la Nazionale)
- Bologna-Torino 1/4/1928: Transfermarkt e Wikipedia danno 2/4
