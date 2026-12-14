/**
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
  '24 domande, circa 5 minuti. Le risposte sono anonime: non chiediamo il tuo nome. ' +
  'Il contatto alla fine \u00e8 facoltativo e lo usiamo solo per invitarti ai test del prototipo.\n\n' +
  'Progetto presentato a HackerSGen 2026.';

const PRESENTAZIONE =
  'VIVO Bracelet, in breve:\n' +
  '\u2022 riconosce da solo una caduta (impatto e immobilit\u00e0)\n' +
  '\u2022 d\u00e0 10 secondi per annullare un falso allarme\n' +
  '\u2022 avvisa la famiglia anche se il battito cardiaco \u00e8 anomalo\n' +
  "\u2022 manda l'allarme sul telefono, con il battito e lo stato della batteria\n" +
  '\u2022 ha un solo tasto SOS, niente menu da imparare';

const SEZIONI = [{"t":"Chi sei","p":"Due righe su di te, per capire a chi serve di pi\u00f9 VIVO.","q":[{"id":"ruolo","k":"one","req":1,"l":"Quale di queste descrizioni ti corrisponde di pi\u00f9?","o":["Ho un genitore o un parente anziano","Ho pi\u00f9 di 65 anni","Lavoro in una RSA o in assistenza domiciliare","Sono medico, infermiere o farmacista","Altro"]},{"id":"eta","k":"one","req":1,"l":"Quanti anni hai?","o":["Meno di 25","25\u201334","35\u201344","45\u201354","55\u201364","65\u201374","75 o pi\u00f9"]},{"id":"zona","k":"one","l":"Dove vivi?","o":["Nord Italia","Centro Italia","Sud e isole","Fuori dall'Italia"]},{"id":"solo","k":"one","req":1,"l":"C'\u00e8 un anziano (65+), in famiglia o in una RSA, che passa del tempo da solo?","o":["S\u00ec, vive da solo","S\u00ec, resta solo per molte ore al giorno","S\u00ec, \u00e8 in una RSA e passa molto tempo da solo","No","Sono io l'anziano che vive da solo"]},{"id":"etaAnz","k":"one","l":"Quanti anni ha quella persona?","o":["65\u201374","75\u201384","85 o pi\u00f9","Non applicabile"]}]},{"t":"Il problema","p":"Cadute e preoccupazioni di tutti i giorni.","q":[{"id":"cadute","k":"one","req":1,"l":"Negli ultimi 12 mesi quella persona \u00e8 caduta?","o":["Mai","Una volta","Pi\u00f9 di una volta","Non lo so"]},{"id":"terra","k":"one","l":"\u00c8 mai successo che restasse a terra a lungo prima che qualcuno se ne accorgesse?","o":["S\u00ec","No","Non lo so"]},{"id":"preoc","k":"scale","req":1,"l":"Quanto ti preoccupa che cada quando \u00e8 solo?","e":["Per niente","Moltissimo"]},{"id":"oggi","k":"many","req":1,"l":"Cosa usate oggi per stare tranquilli?","h":"Puoi scegliere pi\u00f9 risposte.","o":["Niente","Telefonate frequenti","Ciondolo o telesoccorso con pulsante","Smartwatch","Telecamere in casa","Badante o assistenza","Altro"]},{"id":"oggiNo","k":"many","l":"Se usate gi\u00e0 qualcosa, cosa non vi convince?","h":"Puoi scegliere pi\u00f9 risposte. Se scegli \"Altro\", scrivi tu cosa.","o":["Costa troppo o richiede un abbonamento","Va premuto: non funziona se la persona sviene o non riesce","\u00c8 scomodo o brutto da portare","\u00c8 troppo complicato da usare","D\u00e0 falsi allarmi","La batteria dura poco","Funziona solo in casa","Non usiamo niente","Altro"]}]},{"t":"La nostra idea","pitch":1,"q":[{"id":"utile","k":"scale","req":1,"l":"Quanto ti sarebbe utile un braccialetto cos\u00ec?","e":["Per niente","Moltissimo"]},{"id":"top3","k":"many","max":3,"req":1,"l":"Quali funzioni sono le pi\u00f9 importanti per te?","h":"Scegline al massimo 3.","o":["Rileva le cadute da solo","Tasto SOS","Avviso in caso di battito anomalo","Funziona senza Wi-Fi (SIM 4G)","Impermeabile, anche sotto la doccia","Batteria che dura molti giorni","Leggero e bello da portare"]},{"id":"indossa","k":"one","req":1,"l":"Secondo te l'anziano lo indosserebbe tutti i giorni?","o":["Sicuramente s\u00ec","Probabilmente s\u00ec","Probabilmente no","Sicuramente no","Non lo so"]},{"id":"sonno","k":"one","req":1,"l":"Secondo te andrebbe aggiunta l'analisi del sonno?","h":"Per esempio ore dormite, risvegli notturni, sonno agitato.","o":["S\u00ec, molto utile","S\u00ec, ma non indispensabile","No, non serve","Non lo so"]},{"id":"gps","k":"one","req":1,"l":"Secondo te andrebbe aggiunto il GPS?","h":"Per sapere dove si trova la persona quando scatta l'allarme, anche fuori casa.","o":["S\u00ec, molto utile","S\u00ec, ma non indispensabile","No, non serve","Non lo so"]},{"id":"ostacoli","k":"many","l":"Cosa potrebbe impedirgli di portarlo?","h":"Puoi scegliere pi\u00f9 risposte.","o":["Non gli piace come appare","\u00c8 scomodo","Si dimentica di ricaricarlo","Non si fida della tecnologia","Non vuole sentirsi controllato","Niente, lo porterebbe"]},{"id":"avviso","k":"many","req":1,"l":"Come vorresti ricevere l'allarme?","h":"Puoi scegliere pi\u00f9 risposte.","o":["Notifica sul telefono","SMS","Chiamata automatica","Email","Avviso anche a un vicino o a un servizio di soccorso"]}]},{"t":"Prezzo e acquisto","p":"Nessun impegno: ci serve solo capire il prezzo giusto.","q":[{"id":"prezzo","k":"one","req":1,"l":"Quanto pagheresti per il braccialetto, una volta sola?","o":["Meno di 50 \u20ac","50\u201399 \u20ac","100\u2013149 \u20ac","150\u2013199 \u20ac","200 \u20ac o pi\u00f9"]},{"id":"modello","k":"one","req":1,"l":"Cosa preferisci?","o":["Prezzo pi\u00f9 alto, ma nessun abbonamento","Prezzo pi\u00f9 basso e un piccolo abbonamento mensile","Mi \u00e8 indifferente"]},{"id":"mese","k":"one","l":"Per avere 4G e GPS fuori casa, quanto pagheresti al mese al massimo?","o":["Niente","Fino a 5 \u20ac","5\u201310 \u20ac","10\u201320 \u20ac","Pi\u00f9 di 20 \u20ac"]},{"id":"dove","k":"many","l":"Dove lo compreresti?","h":"Puoi scegliere pi\u00f9 risposte.","o":["Farmacia","Online","Negozio di elettronica","Su consiglio del medico o dell'ASL","Tramite la RSA o l'assistenza"]},{"id":"compra","k":"scale","req":1,"l":"Se esistesse oggi a un prezzo giusto, quanto \u00e8 probabile che lo compreresti?","e":["Per niente","Sicuramente"]}]},{"t":"Per finire","q":[{"id":"idee","k":"text","l":"C'\u00e8 qualcosa che vorresti dirci o che aggiungeresti al braccialetto? (facoltativo)"},{"id":"contatto","k":"line","l":"Vuoi provare il prototipo? Lascia email o telefono (facoltativo)","h":"Lo usiamo solo per invitarti ai test. Lascia vuoto per restare anonimo."}]}];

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
