# VIVO Bracelet: stato del progetto

> Documento di sintesi ricavato dal sito del progetto (`sito/index.html`) e dal suo README (`sito/README.md`).
> I punti segnati con **[DA COMPLETARE]** sono informazioni che il sito non riporta.

| | |
|---|---|
| **Nome** | VIVO Bracelet |
| **Slogan** | *Il braccialetto che chiede aiuto quando un tuo caro non può* |
| **Contesto** | Progetto presentato a **HackerSGen 2026** |
| **Team** | [DA COMPLETARE] |
| **Scuola / organizzazione** | [DA COMPLETARE] |
| **Data di aggiornamento** | 11 dicembre 2026 |

---

## 1. Il problema

Per un anziano una caduta è un'emergenza che si ripete ogni giorno. Il pericolo maggiore non è la caduta in sé: è restare a terra per ore senza che nessuno lo sappia.

| Dato | Fonte |
|---|---|
| 1 persona su 3 oltre i 65 anni cade almeno una volta all'anno | OMS |
| 684.000 morti all'anno nel mondo per cadute (seconda causa di morte accidentale) | OMS, 2021 |
| 1 italiano su 4 ha più di 65 anni, e la quota cresce | ISTAT |

### Perché le soluzioni esistenti non bastano

- **Ciondolo d'allarme:** va premuto, quindi funziona solo se la persona è cosciente e riesce a usarlo.
- **Telesoccorso tradizionale:** spesso costa un abbonamento mensile e richiede un'installazione in casa.
- **Smartwatch:** sono pensati per sportivi e appassionati di tecnologia, non per chi ha 85 anni.

## 2. La soluzione

Un braccialetto che si indossa e basta: niente pulsanti da ricordare, niente abbonamenti, niente app complicate. Riconosce da solo le cadute e avvisa la famiglia sul telefono.

**Funzioni principali**
- Rilevamento automatico delle cadute (accelerometro e giroscopio letti 100 volte al secondo)
- Tasto SOS unico, senza menu né codici
- Misura del battito al polso, inviata insieme a ogni allarme
- **Avviso alla famiglia anche in caso di battito cardiaco anomalo**
- Notifica push alla famiglia, anche a telefono bloccato, più un'email di riserva

---

## 3. Stato attuale

> Dal sito: *«Il prototipo funziona già: braccialetto, server e app sono online e collegati tra loro.»*

### 3.1 Hardware (prototipo)

| Componente | Funzione |
|---|---|
| Microprocessore **ESP32-S3** | Due core e Wi-Fi |
| Display LCD circolare | Ora, battito, SOS |
| Vetro protettivo | Resistente agli urti |
| Batteria Li-Po 3,7 V | Ricaricabile |
| Sensore ottico e di prossimità | Battito al polso |
| Accelerometro e giroscopio (IMU) | Rilevamento cadute · **modello del chip [DA COMPLETARE]** |
| Ricarica wireless | Modulo e bobina |
| Cassa e cinturino | **Materiale e metodo di stampa o produzione [DA COMPLETARE]** |

Mancano anche questi dati tecnici:
- Capacità della batteria (mAh) e **autonomia reale** **[DA COMPLETARE]**
- Dimensioni e peso del bracciale **[DA COMPLETARE]**
- Modelli esatti del display e del sensore di battito **[DA COMPLETARE]**
- **Costo dei componenti** del prototipo e costo stimato in produzione **[DA COMPLETARE]**

### 3.2 Firmware (C++ su Arduino e FreeRTOS)

**Algoritmo di rilevamento delle cadute**
1. **Caduta libera:** sotto 0,6 g per almeno 60 ms
2. **Impatto:** picco sopra 2,6 g subito dopo; sopra 3,4 g basta anche da solo
3. **Immobilità:** quasi nessun movimento per 1,8 s

Se la persona si muove, l'allarme non parte. Prima dell'invio c'è un **conto alla rovescia di 10 secondi** per annullare (5 secondi con il tasto SOS).

**Affidabilità**
- **Coda degli allarmi:** se manca la rete, l'allarme resta in memoria e il braccialetto riprova ogni 30 secondi.
- **Segnale di vita (heartbeat)** ogni 5 minuti: se il braccialetto si spegne o esce dalla copertura, la famiglia lo vede.
- **Due reti Wi-Fi** (casa e hotspot del telefono), con passaggio automatico dall'una all'altra.
- **Due core separati:** uno gestisce la rete, l'altro solo le cadute.

**Tempo totale:** poco più di 10 secondi dalla caduta alla notifica.

Dati da aggiungere:
- Accuratezza misurata: percentuale di cadute riconosciute e numero di falsi allarmi nei test **[DA COMPLETARE]**
- Numero e tipo di prove svolte, per esempio cadute simulate su materasso **[DA COMPLETARE]**

### 3.3 Server (PHP e MySQL su hosting web normale)

- Account utenti e storico degli eventi
- Associazione braccialetto ↔ familiari tramite numero di serie
- Invio di notifiche Web Push direttamente dal server, senza servizi esterni a pagamento
- Email di riserva

Dati da aggiungere: hosting usato e indirizzo pubblico, se si può mostrare **[DA COMPLETARE]**

### 3.4 App della famiglia (PWA)

- Web app installabile sul telefono come un'app vera
- Mostra lo stato del braccialetto, il battito e lo storico degli eventi
- Quattro stati: **Tutto bene**, **Caduta rilevata**, **Battito anomalo**, **Non raggiungibile**
- In italiano e inglese, con tema chiaro e scuro

Dati da aggiungere: le soglie usate per segnalare un **battito anomalo** (bpm minimo e massimo) **[DA COMPLETARE]**

### 3.5 Sicurezza e privacy

- HTTPS tra braccialetto, server e telefoni
- Braccialetto autenticato con un codice segreto
- Password salvate solo come impronta bcrypt
- Blocco dopo 5 tentativi falliti
- Dati isolati per famiglia (numero di serie)
- Protezioni del browser contro furto di sessione e siti falsi
- **17 controlli di sicurezza automatici su 17 superati**

Dati da aggiungere: aspetti GDPR (consenso, conservazione dei dati sanitari, dove si trova il server) **[DA COMPLETARE]**

### 3.6 Sito di presentazione (cartella `sito/`)

- Sito statico in italiano e inglese, con tema chiaro e scuro
- Modello 3D interattivo del bracciale (Three.js), con 8 gruppi di componenti che si scompongono
- Simulazione dell'app con caduta, conto alla rovescia e annullamento
- Test automatici con Playwright
- Si può aprire con doppio clic su `sito/index.html` o pubblicare su qualsiasi hosting statico

Dati da aggiungere: dove è pubblicato il sito e a quale indirizzo **[DA COMPLETARE]**

---

## 4. Stati futuri (roadmap)

| # | Obiettivo | Cosa porta | Tempistica | Stato |
|---|---|---|---|---|
| 1 | **SIM 4G** | Funziona fuori casa, anche senza Wi-Fi | [DA COMPLETARE] | Da iniziare? |
| 2 | **GPS** | La posizione arriva insieme all'allarme | [DA COMPLETARE] | Opzione da valutare con il questionario |
| 2b | **Analisi del sonno** | Ore dormite, risvegli notturni, sonno agitato | [DA COMPLETARE] | Opzione da valutare con il questionario |
| 3 | **Intelligenza artificiale** | Meno falsi allarmi, imparando dai movimenti | [DA COMPLETARE] | Da iniziare? |
| 4 | **Cassa impermeabile** | Si può tenere sotto la doccia, dove si cade di più | [DA COMPLETARE] | Da iniziare? |
| 5 | **Test sul campo** | Prove con anziani, famiglie e RSA | [DA COMPLETARE] | Da iniziare? |

Punti da chiarire per la roadmap:
- **Ordine di priorità** e **date** (trimestre o mese) **[DA COMPLETARE]**
- **Modello di business:** prezzo di vendita previsto e se ci sarà un costo ricorrente (il sito dice «senza abbonamenti») **[DA COMPLETARE]**
- **Clienti target:** famiglie private, RSA, comuni, ASL? **[DA COMPLETARE]**
- **Partner** già contattati (RSA, aziende, enti) **[DA COMPLETARE]**
- **Certificazioni** necessarie (CE, dispositivo medico sì o no) **[DA COMPLETARE]**
- Fondi o premi cercati dopo HackerSGen **[DA COMPLETARE]**
- Risultato ottenuto a HackerSGen 2026 **[DA COMPLETARE]**

---

## 5. Riepilogo

| Area | Stato |
|---|---|
| Braccialetto (hardware) | ✅ Prototipo funzionante |
| Firmware e algoritmo cadute | ✅ Funzionante |
| Server | ✅ Online |
| App della famiglia (PWA) | ✅ Online, collegata in tempo reale |
| Sicurezza | ✅ 17/17 test superati |
| Sito di presentazione | ✅ Completo (IT/EN, 3D) |
| Questionario di mercato e analisi del Salento | ✅ Pronti (`documenti/mercato/`) |
| 4G, AI, impermeabilità | ⏳ Previsti |
| GPS, analisi del sonno | ❓ Opzioni, si decide con il questionario |
| Test sul campo | ⏳ Previsto |
