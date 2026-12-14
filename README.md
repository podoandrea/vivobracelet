# VIVO Bracelet

Il braccialetto che riconosce da solo le cadute degli anziani e avvisa subito la famiglia sul telefono. Progetto presentato a **HackerSGen 2026**.

**Per partire:** [`documenti/VIVO-Bracelet-Dossier.pdf`](documenti/VIVO-Bracelet-Dossier.pdf) raccoglie in un solo file lo stato del progetto, l'analisi di mercato in Salento, i contatti e il questionario.
La panoramica completa, anche per Claude, è in [`CLAUDE.md`](CLAUDE.md).

## Struttura della repo

```
vivobracelet/
├── CLAUDE.md                  panoramica del progetto (da tenere aggiornata)
├── README.md                  questo file
├── documenti/
│   ├── VIVO-Bracelet-Dossier.pdf   tutto in un PDF
│   ├── progetto/              stato del progetto e roadmap
│   ├── mercato/               analisi del Salento, contatti, questionario
│   │   └── google-moduli/     script per creare il questionario su Google Moduli
│   ├── social/                kit per Facebook, Instagram e TikTok, con le grafiche
│   ├── pdf/                   PDF singoli (questionario, analisi, volantino, kit social)
│   └── strumenti/             domande del questionario e script per rigenerare i PDF
├── dati/                      dati in arrivo
│   ├── team/   hardware/   test/   foto-video/
│   └── mercato/   hackersgen/   business/
├── codice/                    codice in arrivo
│   ├── firmware/   server/   app/
└── sito/                      sito web di presentazione
```

## Comandi utili

Rigenerare i PDF dopo aver cambiato un documento o il questionario:

```sh
pip install markdown
python3 documenti/strumenti/genera_pdf.py
```

Aprire il sito: doppio clic su `sito/index.html`. Per lo sviluppo e i test vedi [`sito/README.md`](sito/README.md).
