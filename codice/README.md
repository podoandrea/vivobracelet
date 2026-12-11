# Codice del braccialetto

Qui va il codice sorgente delle tre parti del sistema, quando arriva.

| Cartella | Cosa contiene |
|---|---|
| `firmware/` | Codice C++ (Arduino e FreeRTOS) dell'ESP32-S3: rilevamento cadute, battito, display, coda allarmi |
| `server/` | Codice PHP e schema del database MySQL: account, storico, notifiche push ed email |
| `app/` | Web app della famiglia (PWA): interfaccia, notifiche, traduzioni |

Non caricare mai password, chiavi segrete o codici dei braccialetti: vanno in un file escluso da git (per esempio `.env`).
