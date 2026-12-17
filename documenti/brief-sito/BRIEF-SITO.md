# Brief per il nuovo sito di VIVO Bracelet

> Questo brief contiene tutti i dati del progetto per costruire un **nuovo sito** di VIVO Bracelet.
> **Regola principale:** usare solo i dati scritti qui. Quello che manca è segnato come **[DA COMPLETARE]**: non va inventato (niente nomi del team, prezzi, date, recensioni o numeri di test non presenti).
> Fonte: repository GitHub `podoandrea/vivobracelet` (file `CLAUDE.md` e cartella `documenti/`). Aggiornato al 17 dicembre 2026.

## 1. Cosa deve fare il sito

- **Presentare VIVO Bracelet** a famiglie, anziani, RSA, giurie e possibili partner.
- **Portare le persone al questionario** di mercato (è l'obiettivo più importante in questo momento).
- **Mostrare che il prototipo funziona già.**
- Lingue: **italiano** (principale) e **inglese**.
- Deve funzionare bene **sul telefono**: molti arriveranno dai social e dal QR code.
- Pubblico principale: figli e familiari tra i 40 e i 65 anni, in Salento (provincia di Lecce).

## 2. Il prodotto in una frase

**VIVO Bracelet è il braccialetto che riconosce da solo le cadute degli anziani e avvisa subito la famiglia sul telefono.**

Slogan usati finora:
- *Il braccialetto che chiede aiuto quando un tuo caro non può.*
- *La tranquillità, al polso.*
- *Un piccolo gesto. Una grande presenza.*
- *Perché nessuno resti a terra da solo.*

Contesto: progetto presentato a **HackerSGen 2026**. Team: **[DA COMPLETARE]**.

## 3. Il problema

Per un anziano il pericolo più grande non è solo la caduta: è **restare a terra per ore, senza che nessuno lo sappia**.

| Dato | Fonte |
|---|---|
| 1 persona su 3 oltre i 65 anni cade almeno una volta all'anno | OMS |
| 684.000 morti all'anno nel mondo per una caduta: la seconda causa di morte per incidente | OMS, 2021 |
| 1 italiano su 4 ha più di 65 anni, e la quota cresce ogni anno | ISTAT |
| La provincia di Lecce è la più anziana della Puglia (indice di vecchiaia 248,5 al 1° gennaio 2026) | ISTAT; Camera di Commercio di Lecce |

**Perché le soluzioni di oggi non bastano**
- **Il ciondolo d'allarme va premuto:** funziona solo se la persona è cosciente e riesce a usarlo.
- **Il telesoccorso tradizionale** spesso richiede un abbonamento mensile e un'installazione in casa.
- **Gli smartwatch sono troppo complicati:** pensati per sportivi e appassionati di tecnologia, non per chi ha 85 anni.

*Serve qualcosa che chieda aiuto anche quando la persona non può farlo. Senza pulsanti da ricordare, senza abbonamenti, senza app complicate.*

## 4. Cosa fa VIVO

| Funzione | Descrizione |
|---|---|
| **Riconosce le cadute da solo** | Accelerometro e giroscopio analizzano il movimento 100 volte al secondo |
| **Tasto SOS** | Un solo tasto per chiedere aiuto, senza menu né codici |
| **Controlla il battito** | Il sensore al polso misura la frequenza e la invia con ogni allarme |
| **Avvisa se il battito è anomalo** | La famiglia riceve un avviso anche in caso di battito cardiaco anomalo |
| **Avvisa la famiglia** | Notifica push sul telefono, anche bloccato, più un'email di riserva |

### Come funziona, passo per passo

1. **Caduta:** il braccialetto riconosce impatto e immobilità.
2. **10 secondi:** conto alla rovescia sullo schermo; se è un falso allarme, si annulla ("Annulla, sto bene").
3. **Invio via Wi-Fi:** l'allarme parte con battito, batteria e forza dell'impatto.
4. **Server:** registra l'evento e trova i familiari di quel braccialetto.
5. **Famiglia avvisata:** notifica push sul telefono, anche bloccato, ed email.

**Poco più di 10 secondi** dalla caduta alla notifica. Con il tasto SOS il conto alla rovescia è di soli **5 secondi**.

### L'algoritmo: come distingue una caduta da un gesto normale

1. **Caduta libera:** per almeno 60 ms il polso "perde peso", sotto 0,6 g.
2. **Impatto:** subito dopo, un picco sopra 2,6 g. Sopra 3,4 g basta anche da solo.
3. **Immobilità:** per 1,8 secondi quasi nessun movimento: la persona non si è rialzata.

Se la persona si muove, niente allarme. E ha sempre 10 secondi per annullarlo.

## 5. L'app della famiglia

Web app che si installa sul telefono come un'app vera (PWA). Mostra lo stato del braccialetto, il battito e lo storico degli eventi. In italiano e inglese, con tema chiaro e scuro.

| Stato | Testo |
|---|---|
| **Tutto bene** | Il braccialetto è attivo e si fa vivo regolarmente |
| **Caduta rilevata** | Notifica push immediata con impatto e battito |
| **Battito anomalo** | Frequenza fuori dalla norma |
| **Non raggiungibile** | Nessun segnale di vita da troppo tempo |

Esempio di notifica (dati di prova, non reali): *CADUTA RILEVATA · VIVO — Maria Rossi: caduta con impatto di 3,9 g · 97 bpm · batteria 84%*

## 6. Affidabilità

- **Nessun allarme perso:** se la rete manca, l'allarme resta in memoria e il braccialetto riprova ogni 30 secondi.
- **Segnale di vita ogni 5 minuti:** se il braccialetto si spegne o esce dalla copertura, la famiglia lo vede.
- **Due reti Wi-Fi:** casa e hotspot del telefono; se una non risponde, passa da sola all'altra.
- **Due cervelli separati:** un core del processore pensa solo alla rete, l'altro solo alle cadute.

## 7. Sicurezza e privacy

- Connessione cifrata **HTTPS** tra braccialetto, server e telefoni
- **Braccialetto autenticato** con un codice segreto
- **Password mai salvate in chiaro** (bcrypt)
- **Blocco dopo 5 tentativi** sbagliati
- **Ogni famiglia vede solo i suoi dati** (isolati per numero di serie)
- **Protezioni del browser attive** contro furto di sessione e siti falsi
- **17 controlli di sicurezza su 17 superati** nei test automatici

## 8. Dentro il braccialetto (hardware)

| Componente | Funzione |
|---|---|
| Vetro protettivo | Resistente agli urti |
| Display LCD circolare | Ora, battito, SOS |
| Microprocessore ESP32-S3 | Due core, Wi-Fi |
| Batteria Li-Po 3,7 V | Ricaricabile |
| Sensori ottico e di prossimità | Battito al polso |
| Ricarica wireless | Modulo e bobina |
| Cassa e cinturino | Dimensioni dal modello 3D: cassa di circa 46 mm, cinturino di circa 22 mm (da confermare) |

Non ancora disponibili: capacità della batteria, autonomia, peso, modelli esatti dei sensori **[DA COMPLETARE]**.

## 9. Tecnologia

| Parte | Tecnologia |
|---|---|
| Braccialetto | C++ su Arduino e FreeRTOS: rilevamento cadute e battito, coda allarmi, segnale di vita |
| Server | PHP e MySQL su un normale hosting web: account, storico, invio notifiche |
| App della famiglia | Web app installabile (PWA), notifiche Web Push standard |

*Nessun servizio esterno a pagamento: le notifiche partono direttamente dal nostro server.*

**Stato:** il prototipo funziona già: braccialetto, server e app sono online e collegati tra loro.

## 10. Prossimi passi

| Passo | Cosa porta |
|---|---|
| SIM 4G | Funziona anche fuori casa, senza Wi-Fi |
| Intelligenza artificiale | Meno falsi allarmi, imparando dai movimenti |
| Cassa impermeabile | Da tenere anche sotto la doccia, dove si cade di più |
| Test sul campo | Con anziani, famiglie e RSA |
| **In valutazione** con il questionario: GPS | La posizione arriva insieme all'allarme |
| **In valutazione** con il questionario: analisi del sonno | Ore dormite, risvegli notturni, sonno agitato |

## 11. Il questionario (invito principale del sito)

- **Link:** https://docs.google.com/forms/d/e/1FAIpQLSc_bhV1TaE2sub0zut9C1tplW2d4hueCFavTtJujL0RWeJZcg/viewform
- 24 domande, circa 5 minuti, **anonimo**.
- QR code nella cartella `immagini/qr-questionario.png` (e `.svg`).
- Testo suggerito per il pulsante: **"Rispondi al questionario"** oppure **"Ci aiuti con 5 minuti?"**.
- Chi lascia il contatto alla fine può partecipare ai **test del prototipo**.

## 12. Marchio

| Elemento | Valore |
|---|---|
| Nome | **VIVO Bracelet** (sempre con "Bracelet": "Vivo" è anche una marca di smartphone) |
| Logo | Orologio nero con battito rosso, scritta VIVO nera con I e O rosse, sotto "BRACELET" |
| Blu VIVO | `#1D56C4` |
| Rosso VIVO | `#D92F3A` |
| Testo scuro | `#0B1527` |
| Sfondo chiaro | `#F4F6F9` / `#FFFFFF` |
| Carattere | **Geist** (Google Fonts), lo stesso del sito attuale |
| Hashtag | #VIVOBracelet |

**Tono:** semplice, sincero, rispettoso degli anziani. Siamo un gruppo di ragazzi con un **prototipo**, non un'azienda che vende.
**Da evitare:** promesse mediche ("salva la vita", "previene le cadute"), prezzi e date di uscita, foto di anziani reali senza consenso.

## 13. File nella cartella

| File | Cosa è |
|---|---|
| `immagini/vivo-logo.png` | Logo originale |
| `immagini/vivo-logo-clear.png` | Logo senza sfondo, ritagliato (da usare sul sito) |
| `immagini/profilo-icona.png` | Solo l'orologio del logo (favicon, icone) |
| `immagini/prototipo.jpg` | Il braccialetto al polso con il tasto SOS e l'app aperta sul telefono |
| `immagini/scheda.jpg` | Il prototipo elettronico con la bobina di ricarica |
| `immagini/componenti.jpg` | Vista esplosa con i componenti etichettati |
| `immagini/qr-questionario.png` / `.svg` | QR code del questionario |
| `immagini/copertina-facebook.png`, `post-questionario.png`, `storia-questionario.png` | Grafiche social, utili come riferimento di stile |
| `modello-3d/vivo-bracelet.glb` | Modello 3D del braccialetto (compresso con Draco, 8 gruppi di componenti) |
| `modello-3d/draco/` | Decoder Draco necessario per aprire il modello con Three.js |
| `sito-attuale/` | Il sito attuale completo, come riferimento: testi in italiano e inglese (`index.html`, `src/app.js`), demo dell'app e modello 3D interattivo |

## 14. Cosa manca (non inventare)

- Nomi, foto e ruoli del team; scuola o organizzazione
- Risultato a HackerSGen 2026
- Prezzo, data di uscita, dove comprarlo
- Autonomia della batteria, peso, modelli dei sensori
- Accuratezza misurata (cadute riconosciute, falsi allarmi)
- Indirizzi dei profili social (Facebook, Instagram, TikTok): in preparazione, username previsto **@vivobracelet**
- Email di contatto del progetto
- Dominio e hosting del sito

Per queste parti il sito può avere uno spazio segnaposto ben visibile da completare, oppure non mostrarle.
