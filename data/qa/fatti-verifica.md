# Verifica dei fatti

Registro della sessione di verifica su `data/facts.json`. Chi raccoglie un nuovo blocco legge prima gli errori ricorrenti e l'elenco dei fatti eliminati.

## Errori ricorrenti

1. **Giorno preso da una fonte moderna quando il giornale dell'epoca dice altro.** Per i fatti prima del 2000 cercare sempre il quotidiano del giorno dopo **e di quello successivo**: l'Unità è su `archivio.unita.news/assets/main/AAAA/MM/GG/page_NNN.pdf` (se la pagina sportiva non è quella, provare i numeri vicini). «Ieri» e la data del dispaccio danno il giorno.
2. **Conseguenze messe nel giorno del fatto.** Allenatori, dirigenti e nomine arrivati dopo non vanno nel testo, in `coaches` o in `others`.
3. **Persone con scheda lasciate in `others` o dimenticate.** Cercare ogni nome in `players.json` e `coaches.json`, comprese le contropartite di uno scambio e i pionieri (Louis Rauch ha una scheda giocatore).
4. **Ruoli generici o successivi.** In `others` va la carica che la persona aveva quel giorno (consigliere, nuovo proprietario), non quella che avrà.
5. **`supports` più largo della pagina.** Scrivere solo ciò che si legge in quella pagina; se un dettaglio è in una fonte sola, dirlo in `notes`.
6. **Date sbagliate su fonti di solito buone.** La storia sul sito del Bologna mette la cessione di Savoldi nel 1974 e la morte di Dall'Ara tre giorni prima dello spareggio (sono quattro); la cronologia della Biblioteca Salaborsa mette nel 1993 il fallimento al 13 giugno (è il 18) e l'asta al 26 (è il 28), e l'arrivo di Baggio al 19 luglio 1997 (la firma è del 18).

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
