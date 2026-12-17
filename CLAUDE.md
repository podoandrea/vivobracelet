# VIVO Bracelet: panoramica per Claude

> Questo file serve a dare a Claude (o a chiunque) un quadro completo del progetto in un minuto.
> Claude Code lo legge in automatico quando apre la repo. In altre chat basta chiedere: "leggi CLAUDE.md della repo podoandrea/vivobracelet".
> **Tenerlo aggiornato** ogni volta che arrivano dati nuovi o cambia qualcosa.

Ultimo aggiornamento: 11 dicembre 2026

## Il progetto in breve

**VIVO Bracelet** è un braccialetto per anziani che **riconosce da solo le cadute** e **avvisa subito la famiglia** sul telefono. Presentato a **HackerSGen 2026**. Il team è salentino; il primo mercato di prova è la **provincia di Lecce**.

- **Problema:** per un anziano il pericolo non è solo cadere, ma restare a terra per ore senza che nessuno lo sappia. 1 over 65 su 3 cade ogni anno (OMS).
- **Concorrenti:** ciondolo d'allarme (va premuto), telesoccorso (abbonamento e installazione), smartwatch (troppo complicati).
- **Come funziona:** caduta libera sotto 0,6 g per 60 ms, impatto sopra 2,6 g (o 3,4 g da solo), immobilità per 1,8 s. Poi 10 secondi per annullare (5 con il tasto SOS), invio via Wi-Fi, notifica push ed email alla famiglia.
- **Funzioni attuali:** rilevamento cadute, tasto SOS, misura del battito, **avviso in caso di battito anomalo**, notifica push anche a telefono bloccato, email di riserva.
- **Affidabilità:** coda degli allarmi se manca la rete (riprova ogni 30 s), segnale di vita ogni 5 minuti, due reti Wi-Fi, due core separati (rete e cadute).
- **Tecnologia:** ESP32-S3 con C++, Arduino e FreeRTOS; server PHP e MySQL su hosting normale; app della famiglia come PWA con Web Push (italiano e inglese).
- **Hardware:** display LCD circolare, vetro protettivo, batteria Li-Po 3,7 V, sensore ottico e di prossimità, ricarica wireless con bobina. Il modello 3D indica una cassa di circa 46 mm e un cinturino di circa 22 mm (da confermare sul prototipo).
- **Sicurezza:** HTTPS, braccialetto autenticato con codice segreto, password in bcrypt, blocco dopo 5 tentativi, dati isolati per famiglia, 17 test di sicurezza su 17 superati.

## Stato attuale

| Parte | Stato |
|---|---|
| Prototipo hardware, firmware, server, app | Funzionanti e collegati tra loro |
| Sito di presentazione | Completo (IT/EN, modello 3D interattivo) in `sito/` |
| Questionario di mercato | Pronto: 24 domande, in PDF da stampare e **online su Google Moduli** (link e QR code in `documenti/mercato/google-moduli/LINK.md`) |
| Analisi del Salento e contatti | Pronte, alcuni dati da verificare |
| Prossimi passi previsti | SIM 4G, intelligenza artificiale contro i falsi allarmi, cassa impermeabile, test sul campo |
| Opzioni da decidere con il questionario | **GPS** e **analisi del sonno** |

## Dove si trova cosa

| Percorso | Contenuto |
|---|---|
| `documenti/VIVO-Bracelet-Dossier.pdf` | **Tutto in un PDF:** stato, analisi, contatti, questionario |
| `documenti/progetto/stato-e-roadmap.md` | Stato dettagliato del progetto e roadmap, con i dati ancora mancanti |
| `documenti/mercato/analisi-salento.md` | Dove e a chi fare il questionario in Salento: territorio, gruppi, canali social, RSA, calendario, messaggi pronti |
| `documenti/mercato/contatti.md` | Recapiti di RSA, associazioni, sindacati dei pensionati e media, con lo stato di ogni contatto |
| `documenti/mercato/questionario.md` | Testo del questionario |
| `documenti/brief-sito/BRIEF-SITO.md` | Brief con tutti i dati per costruire un nuovo sito (contenuti, marchio, file, cosa manca) |
| `documenti/social/` | **Kit social** per Facebook, Instagram e TikTok (`kit-social.md`: nomi, bio, regole, primi post, idee video, risposte ai commenti) e grafiche pronte in `grafiche/` |
| `documenti/mercato/post-social.md` | Post pronti per Facebook, gruppi dei paesi e WhatsApp, con il link del questionario |
| `documenti/mercato/google-moduli/` | Link del questionario online, QR code, script `crea-modulo.gs` e istruzioni |
| `documenti/pdf/` | PDF singoli: questionario (con QR code), volantino A4 con QR code, analisi con contatti |
| `documenti/strumenti/` | `questionario.json` (domande), `genera_pdf.py` (rigenera i PDF) e `genera_google_moduli.py` (rigenera lo script di Google Moduli) |
| `sito/` | Sito web di presentazione (vedi `sito/README.md`) |
| `dati/` | Dati in arrivo: team, hardware, test, foto e video, mercato, HackerSGen, business |
| `codice/` | Codice in arrivo: firmware, server, app |

## Dati che ancora mancano

Chiederli all'utente se servono, e segnarli in `documenti/progetto/stato-e-roadmap.md` quando arrivano:

1. Team, ruoli, scuola, mentor; risultato a HackerSGen
2. Modelli esatti di accelerometro e giroscopio, sensore di battito, display
3. Batteria (mAh), autonomia, peso, dimensioni reali, materiale della cassa
4. Costo dei componenti e costo in produzione
5. Accuratezza del rilevamento (cadute riconosciute, falsi allarmi, numero di prove)
6. Soglie del battito anomalo (bpm minimo e massimo)
7. Hosting e indirizzi di server e sito; gestione GDPR
8. Date e priorità della roadmap; prezzo; clienti target; partner; certificazioni; budget per social e stampe
9. Pagine social di VIVO (esistono già?)
10. Elenco completo delle RSA dell'ASL Lecce; percentuale di over 65 in provincia

## Come lavorare su questa repo

- **Lingua:** l'utente scrive in italiano; rispondere in italiano, in modo semplice.
- **Documenti:** dopo aver modificato un Markdown in `documenti/` o le domande in `questionario.json`, rigenerare i PDF con `python3 documenti/strumenti/genera_pdf.py` (servono `pip install markdown` e Node con Playwright). Se cambiano le domande, rigenerare anche lo script di Google Moduli con `python3 documenti/strumenti/genera_google_moduli.py`.
- **Dati nuovi:** metterli nella sottocartella giusta di `dati/` o `codice/`, poi aggiornare `stato-e-roadmap.md` e questo file.
- **Sito:** tutti i percorsi sono relativi a `sito/`. Si apre con doppio clic su `sito/index.html`. I test sono in `sito/tests/` (da lanciare dentro `sito/`).
- **Non inventare dati:** quello che non è nei file va chiesto all'utente o segnato come **[DA COMPLETARE]**.
