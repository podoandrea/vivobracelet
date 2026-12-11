# Creare il questionario su Google Moduli

Lo script `crea-modulo.gs` crea da solo il questionario VIVO su Google Moduli, con tutte le 24 domande, e un Foglio Google dove arrivano le risposte. Serve un account Google; ci vogliono circa 3 minuti.

## Passaggi

1. Apri **https://script.google.com** con il tuo account Google e premi **Nuovo progetto**.
2. Cancella il testo che trovi nell'editor (`function myFunction() { }`).
3. Apri il file `crea-modulo.gs` di questa cartella, copia **tutto** il contenuto e incollalo nell'editor.
4. Premi l'icona del dischetto per **salvare**. Se vuoi, rinomina il progetto in "VIVO questionario".
5. In alto, nel menu a tendina accanto a "Debug", controlla che sia scelta la funzione **`creaModulo`**, poi premi **▷ Esegui**.
6. La prima volta Google chiede le autorizzazioni:
   - premi **Rivedi autorizzazioni** e scegli il tuo account;
   - se compare "Google non ha verificato questa app", premi **Avanzate** e poi **Vai a VIVO questionario (non sicuro)**. È normale: lo script l'hai creato tu e lavora solo sul tuo Google Drive;
   - premi **Consenti**.
7. Aspetta che in basso, nel **Log di esecuzione**, compaia "Esecuzione completata". Lì trovi tre link:
   - **Link da condividere**: quello da mandare su Facebook, WhatsApp e da trasformare in QR code;
   - **Link per modificare il modulo**: per cambiare testi, colori e immagine di intestazione;
   - **Foglio delle risposte**: il Foglio Google dove arrivano le risposte.

Il modulo e il foglio compaiono anche nel tuo Google Drive.

**Esegui lo script una volta sola:** ogni esecuzione crea un nuovo modulo. Se per errore ne hai creati due, cancella quello in più da Google Drive.

## Dopo averlo creato

- **Aspetto:** apri il modulo con il link per modificarlo, premi l'icona della tavolozza ("Personalizza tema") e scegli il blu VIVO `#1D56C4`. Puoi caricare come intestazione il logo `sito/img/vivo-logo.png`.
- **Prova:** apri il link da condividere e compila il modulo una volta, per vedere che tutto funzioni. Poi cancella quella risposta dal foglio.
- **QR code:** dal modulo premi **Invia**, scegli l'icona del link e accorcia l'URL. Per il QR code puoi usare la funzione "Crea codice QR" di Chrome (tasto destro sulla pagina del modulo aperto).
- **Accesso:** da **Impostazioni → Risposte** controlla che **non** sia attivo "Limita a 1 risposta" e che **non** sia richiesto l'accesso a Google, altrimenti chi non ha un account Google non può rispondere.
- **Risposte su carta:** i questionari compilati a mano si possono inserire nel modulo dal link da condividere, così finiscono tutti nello stesso foglio.

## Cosa fa lo script

- Crea le 5 sezioni del questionario, ognuna su una pagina, con la barra di avanzamento.
- Mette la presentazione di VIVO all'inizio della sezione "La nostra idea".
- Rende obbligatorie le 15 domande segnate con * nel PDF.
- Nella domanda sulle funzioni più importanti accetta al massimo 3 scelte.
- Per le risposte "Altro" lascia scrivere un testo libero.
- Non raccoglie le email di chi risponde.
- Collega un Foglio Google per le risposte.

## Se cambiano le domande

Le domande sono in `documenti/strumenti/questionario.json`. Dopo averle cambiate, rigenerare lo script e i PDF:

```sh
python3 documenti/strumenti/genera_google_moduli.py
python3 documenti/strumenti/genera_pdf.py
```

Se il modulo è già stato pubblicato e ha già delle risposte, è meglio cambiare le domande a mano dal link per modificarlo, invece di crearne uno nuovo.
