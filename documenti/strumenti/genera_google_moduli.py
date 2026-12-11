"""Crea lo script per Google Moduli a partire da questionario.json.

Uso (dalla cartella principale della repo):
    python3 documenti/strumenti/genera_google_moduli.py

Produce documenti/mercato/google-moduli/crea-modulo.gs, da incollare su script.google.com
(istruzioni in documenti/mercato/google-moduli/ISTRUZIONI.md).
"""
import json, pathlib

DOC = pathlib.Path(__file__).resolve().parent.parent
sections = json.loads((DOC / 'strumenti' / 'questionario.json').read_text())
total = sum(len(s['q']) for s in sections)

GS = r'''/**
 * VIVO Bracelet: crea il questionario su Google Moduli.
 * File generato da documenti/strumenti/genera_google_moduli.py: per cambiare le domande
 * modificare documenti/strumenti/questionario.json e rigenerarlo.
 *
 * Come usarlo: vedi ISTRUZIONI.md nella stessa cartella.
 */

const TITOLO = 'Questionario VIVO Bracelet';

const DESCRIZIONE =
  'Stiamo sviluppando VIVO, un braccialetto che riconosce da solo le cadute degli anziani e avvisa subito la famiglia sul telefono. ' +
  'Le tue risposte ci dicono cosa conta per te, cosa usi oggi e quanto saresti disposto a spendere.\n\n' +
  '__TOTALE__ domande, circa 5 minuti. Le risposte sono anonime: non chiediamo il tuo nome. ' +
  'Il contatto alla fine è facoltativo e lo usiamo solo per invitarti ai test del prototipo.\n\n' +
  'Progetto presentato a HackerSGen 2026.';

const PRESENTAZIONE =
  'VIVO Bracelet, in breve:\n' +
  '• riconosce da solo una caduta (impatto e immobilità)\n' +
  '• dà 10 secondi per annullare un falso allarme\n' +
  '• avvisa la famiglia anche se il battito cardiaco è anomalo\n' +
  "• manda l'allarme sul telefono, con il battito e lo stato della batteria\n" +
  '• ha un solo tasto SOS, niente menu da imparare';

const SEZIONI = __DATI__;

function creaModulo() {
  const form = FormApp.create(TITOLO);
  form.setDescription(DESCRIZIONE)
      .setCollectEmail(false)
      .setLimitOneResponsePerUser(false)
      .setProgressBar(true)
      .setShowLinkToRespondAgain(false)
      .setConfirmationMessage('Grazie, risposte ricevute! Il tuo aiuto ci serve a costruire un braccialetto che le famiglie vogliano davvero usare.');

  SEZIONI.forEach((sez, i) => {
    let aiuto = sez.p || '';
    if (sez.pitch) aiuto = (aiuto ? aiuto + '\n\n' : '') + PRESENTAZIONE;
    if (i === 0) form.addSectionHeaderItem().setTitle(sez.t).setHelpText(aiuto);
    else form.addPageBreakItem().setTitle(sez.t).setHelpText(aiuto);

    sez.q.forEach(q => {
      let item;
      if (q.k === 'one' || q.k === 'many') {
        let opzioni = q.o.slice();
        const altro = opzioni[opzioni.length - 1] === 'Altro';
        if (altro) opzioni.pop();
        item = q.k === 'one' ? form.addMultipleChoiceItem() : form.addCheckboxItem();
        item.setChoiceValues(opzioni);
        if (altro) item.showOtherOption(true);
        if (q.max) {
          item.setValidation(FormApp.createCheckboxValidation()
            .setHelpText('Scegline al massimo ' + q.max + '.')
            .requireSelectAtMost(q.max)
            .build());
        }
      } else if (q.k === 'scale') {
        item = form.addScaleItem().setBounds(1, 5).setLabels(q.e[0], q.e[1]);
      } else if (q.k === 'text') {
        item = form.addParagraphTextItem();
      } else {
        item = form.addTextItem();
      }
      item.setTitle(q.l);
      if (q.h) item.setHelpText(q.h);
      if (q.req) item.setRequired(true);
    });
  });

  // Foglio Google dove arrivano le risposte
  const foglio = SpreadsheetApp.create(TITOLO + ' (risposte)');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, foglio.getId());

  Logger.log('Link da condividere: ' + form.getPublishedUrl());
  Logger.log('Link per modificare il modulo: ' + form.getEditUrl());
  Logger.log('Foglio delle risposte: ' + foglio.getUrl());
}
'''

out = DOC / 'mercato' / 'google-moduli' / 'crea-modulo.gs'
out.parent.mkdir(parents=True, exist_ok=True)
code = GS.replace('__TOTALE__', str(total)).replace('__DATI__', json.dumps(sections, ensure_ascii=True, separators=(',', ':')))
# Solo caratteri ASCII: le lettere accentate diventano sequenze \\uXXXX, così il copia-incolla non può rovinarle
code = ''.join(c if ord(c) < 128 else '\\u%04x' % ord(c) for c in code)
out.write_text(code)
print('creato', out)
