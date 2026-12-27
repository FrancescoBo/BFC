# Verifica dei fatti

Registro della sessione di verifica su `data/facts.json`. Chi raccoglie un nuovo blocco legge prima gli errori ricorrenti e l'elenco dei fatti eliminati.

## Errori ricorrenti

1. **Giorno preso da una fonte moderna quando il giornale dell'epoca dice altro.** Per i fatti prima del 2000 cercare sempre il quotidiano del giorno dopo **e di quello successivo**: l'Unità è su `archivio.unita.news/assets/main/AAAA/MM/GG/page_NNN.pdf` (se la pagina sportiva non è quella, provare i numeri vicini). «Ieri» e la data del dispaccio danno il giorno.
2. **Conseguenze messe nel giorno del fatto.** Allenatori, dirigenti e nomine arrivati dopo non vanno nel testo, in `coaches` o in `others`.
3. **Persone con scheda lasciate in `others` o dimenticate.** Cercare ogni nome in `players.json` e `coaches.json`, comprese le contropartite di uno scambio e i pionieri (Louis Rauch ha una scheda giocatore).
4. **Ruoli generici o successivi.** In `others` va la carica che la persona aveva quel giorno (consigliere, nuovo proprietario), non quella che avrà.
5. **`supports` più largo della pagina.** Scrivere solo ciò che si legge in quella pagina; se un dettaglio è in una fonte sola, dirlo in `notes`.
6. **Date sbagliate su fonti di solito buone.** La storia sul sito del Bologna mette la cessione di Savoldi nel 1974 e la morte di Dall'Ara tre giorni prima dello spareggio (sono quattro); la cronologia della Biblioteca Salaborsa mette nel 1993 il fallimento al 13 giugno (è il 18) e l'asta al 26 (è il 28), e l'arrivo di Baggio al 19 luglio 1997 (la firma è del 18).
7. **Annunci presi per fatti avvenuti.** «Oggi passa la visita medica», «da martedì gli allenamenti» sono previsioni: il giorno vale solo se il giornale successivo racconta che è successo. Altrimenti si sceglie il fatto già compiuto nel dispaccio, oppure si scende al mese.
8. **Acquisti mai andati in porto, o arrivati molto dopo.** Per ogni acquisto cercare in archivio la prima presenza: se manca (Thillberg) o arriva un anno dopo (Haller), il testo deve dirlo. È l'unica eccezione alla regola 2, e la frase va al futuro («arriverà solo nel 1962»).
9. **Cognomi scritti male dal giornale.** «Turci» era Giorgio Turchi, che ha una scheda. Prima di scrivere «non ha una scheda» provare le varianti del cognome e la squadra di provenienza.
10. **Giocatori già in rosa presentati come nuovi.** Jensen, Pilmark e García nel 1951 tornavano dalle vacanze. Anche qui basta la prima presenza in archivio.

## Fatti eliminati

Nessuno finora.

## Blocco 0, prova (27 dicembre 2026)

15 fatti controllati: 15 verificati, 0 discordanti, 0 ancora da verificare, 0 eliminati.

| id | esito | che cosa è stato corretto |
|---|---|---|
| `1909-10-03-fondazione-ronzani` | verificato | Rauch spostato in `players` (ha una scheda); Arnstein da «socio fondatore» a «consigliere». In nota lo statuto datato 6 ottobre |
| `1925-06-12-prima-pietra-littoriale` | verificato | finanziamento: non solo la sottoscrizione, anche governo e partito fascista. Il sito del Bologna conferma la visita del re, non la prima pietra |
| `1964-06-03-morte-dall-ara` | verificato | data giusta; testo precisato (sede della Lega, incontro con Moratti, infarto) |
| `1964-06-13-goldoni-candidato-presidenza` | verificato | ruolo di Goldoni quel giorno: consigliere; rilevanza da 2 a 1. Il giorno poggia sulla sola Unità |
| `1975-07-09-savoldi-al-napoli` | verificato | **data dal 9 al 10 luglio**; `date_type` da `firma` ad `annuncio`; aggiunti Clerici e Rampanti in `players` |
| `1993-06-26-gazzoni-rileva-bologna` | verificato | **data dal 26 al 28 giugno**; tolti Zaccheroni e Pecci, non ancora scelti; Gazzoni «nuovo proprietario»; aggiunto il prezzo |
| `1997-07-18-baggio-al-bologna` | verificato | niente; aggiunta una fonte |
| `2009-02-12-morte-bulgarelli` | verificato | niente nel testo; precisati i `supports` |
| `2010-08-29-esonero-colomba` | verificato | niente; aggiunta una fonte |
| `2014-10-16-presentazione-tacopina-saputo` | verificato | rilevanza da 3 a 2; testo ritoccato |
| `2018-06-26-maglie-stemma-liu-jo` | verificato | `supports` del sito ufficiale (non descrive lo stemma); rilevanza da 2 a 1 |
| `2019-11-08-orsolini-prima-convocazione` | verificato | niente nel testo; precisato un `supports` |
| `2022-12-16-morte-mihajlovic` | verificato | tolto Saputo da `others` (non c'entra con il testo); aggiunto il luogo |
| `2024-07-29-calafiori-all-arsenal` | verificato | niente nel testo; aggiunto il comunicato del Bologna |
| `2025-07-23-abbonamenti-vendita-libera` | verificato | «ricevitorie» in «punti vendita»; aggiunte le 20.000 tessere di fine giornata |

I due avvisi di `check_data.py` (Savoldi e Gazzoni) sono voluti: tra le fonti resta quella con la data scartata, spiegata in `notes`.

Non è stato possibile aprire: l'articolo del Mattino sui 50 anni dell'affare Savoldi, e l'Unità del 26 giugno 1993.

## Blocco 2 (27 dicembre 2026)

12 fatti controllati: 12 verificati, 0 discordanti, 0 ancora da verificare, 0 eliminati. Date sbagliate: 2 su 12. Altri fatti con errori o omissioni nel contenuto: 4 (Bacci, Thillberg, Haller, sentenza del 20 marzo). Tutte le pagine dell'Unità citate sono state rilette sull'immagine.

| id | esito | che cosa è stato corretto |
|---|---|---|
| `1951-08-07-raduno-turci-danesi` | verificato | **data dal 7 al 6 agosto** e fatto cambiato: l'inizio degli allenamenti era solo previsto, è certo l'acquisto dal Carpi; «Turci» è Giorgio Turchi, aggiunto in `players`; `date_type` da `evento` ad `annuncio`, categoria `mercato` |
| `1952-07-05-viani-firma` | verificato | niente; aggiunte due fonti |
| `1952-07-18-cappello-radiato` | verificato | aggiunta la riduzione successiva a un anno; aggiunta una fonte |
| `1952-08-11-bacci-comproprieta` | verificato | aggiunta la stagione all'Udinese, che spiega perché il sito ufficiale lo dice arrivato da lì |
| `1953-02-07-cappello-squalifica-ridotta` | verificato | aggiunta l'assoluzione in pretura; aggiunta una fonte |
| `1955-08-16-thillberg-dellinnocenti` | verificato | Thillberg non era preso ma opzionato per dieci giorni, e non giocò mai nel Bologna: titolo e testo rifatti; rilevanza da 1 a 2 |
| `1959-08-04-raduno-dall-ara-demarco` | verificato | testo precisato (secondo raduno, documenti da oriundo); aggiunta una fonte |
| `1961-07-09-janich-visite` | verificato | **data dal 9 luglio al solo mese**: la visita medica del 9 era annunciata, non raccontata. Testo rifatto sull'acquisto; aggiunto Bernardini |
| `1961-08-06-haller-accordo` | verificato | data giusta, ma Haller arrivò solo nell'estate 1962: titolo e testo rifatti |
| `1964-03-04-bologna-positivita-doping` | verificato | aggiunto l'esito finale; aggiunta una fonte |
| `1964-03-20-doping-tre-punti-bernardini` | verificato | spiegati i tre punti (due della partita persa più uno); giocatori «non puniti» invece di «assolti»; aggiunto il ricorso |
| `1964-05-16-doping-appello-punti-restituiti` | verificato | aggiunta la formula dubitativa; aggiunte due fonti |

Poggiano per il giorno sulla sola Unità: Turchi, Viani, Bacci, Thillberg, raduno 1959, accordo per Haller.

L'avviso di `check_data.py` sul 20 marzo 1964 è voluto: Avvenire indica il 27, come spiegato in `notes`.

Non è stato possibile aprire: AugsburgWiki su Haller (nel risultato di ricerca indica un contratto il 30 marzo 1961) e le schede di Cappello, Janich e Demarco sul sito del Bologna.
