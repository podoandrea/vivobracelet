"""Genera i PDF della cartella documenti/ a partire dai file Markdown e da questionario.json.

Uso (dalla cartella principale della repo):
    pip install markdown
    python3 documenti/strumenti/genera_pdf.py

Serve Node.js con Playwright e Chromium installati (require('playwright') deve funzionare).
Produce:
    documenti/VIVO-Bracelet-Dossier.pdf        tutto insieme: stato, analisi, contatti, questionario
    documenti/pdf/Questionario-VIVO-Bracelet.pdf
    documenti/pdf/Volantino-QR-Questionario-VIVO.pdf   volantino A4 con il QR code
    documenti/pdf/Kit-Social-VIVO.pdf   kit per Facebook, Instagram e TikTok
    documenti/pdf/Analisi-Salento-VIVO.pdf
    documenti/pdf/Analisi-Salento-e-Questionario-VIVO.pdf   analisi, contatti e questionario
"""
import base64, html, json, pathlib, re, subprocess, tempfile, datetime
import markdown

DOC = pathlib.Path(__file__).resolve().parent.parent
TOOLS = DOC / 'strumenti'
QR = DOC / 'mercato' / 'google-moduli' / 'qr-questionario.png'
LINK = 'https://docs.google.com/forms/d/e/1FAIpQLSc_bhV1TaE2sub0zut9C1tplW2d4hueCFavTtJujL0RWeJZcg/viewform'


def qr_src():
    return 'data:image/png;base64,' + base64.b64encode(QR.read_bytes()).decode() if QR.exists() else ''

FONT = '<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&display=swap" rel="stylesheet">'
CSS = """
@page{size:A4;margin:16mm 16mm 18mm}
*{box-sizing:border-box}
body{font:10pt/1.5 Geist,Arial,sans-serif;color:#0b1527;margin:0}
h1{background:#1d56c4;color:#fff;border-radius:10px;padding:16px 20px;font-size:20pt;line-height:1.1;margin:0 0 10px}
h2{color:#1d56c4;font-size:14pt;margin:20px 0 6px;break-after:avoid}
h3{font-size:11.5pt;margin:14px 0 4px;break-after:avoid}
blockquote{margin:8px 0;padding:6px 12px;border-left:4px solid #d92f3a;background:#f4f6f9;border-radius:0 8px 8px 0}
blockquote p{margin:4px 0}
table{border-collapse:collapse;width:100%;margin:6px 0 10px;font-size:8.8pt}
tr{break-inside:avoid}
th{background:#e6eefc;text-align:left}
th,td{border:1px solid #cfd7e3;padding:5px 7px;vertical-align:top}
td{overflow-wrap:break-word;hyphens:manual}
hr{border:0;border-top:1px solid #cfd7e3;margin:16px 0}
code{font-size:9pt;background:#f4f6f9;padding:1px 4px;border-radius:4px}
pre{background:#f4f6f9;border:1px solid #cfd7e3;border-radius:8px;padding:10px 12px;white-space:pre-wrap;break-inside:avoid}
pre code{background:none;padding:0;font:9.5pt/1.5 Geist,Arial,sans-serif}
a{color:#1d56c4;overflow-wrap:anywhere}
.tag{background:#fde8ea;color:#b0222d;font-weight:600;font-size:8.5pt;padding:1px 5px;border-radius:4px}
ul,ol{padding-left:20px}li{margin:2px 0}
.part{break-before:page}
p img{max-width:100%;max-height:120mm;display:block;margin:6px auto;border:1px solid #cfd7e3;border-radius:6px}
.cover{height:250mm;display:flex;flex-direction:column;justify-content:space-between;background:#1d56c4;color:#fff;border-radius:14px;padding:22mm 18mm}
.cover .logo{display:inline-block;background:#fff;color:#d92f3a;font-weight:700;font-size:26pt;padding:4px 16px;border-radius:12px}
.cover h1{background:none;padding:0;font-size:34pt;margin:18mm 0 6mm}
.cover p{font-size:13pt;max-width:140mm;margin:0 0 4mm}
.cover ol{font-size:12.5pt;line-height:1.9;padding-left:22px}
.cover small{font-size:10pt;opacity:.85}
/* questionario */
.qhead{background:#1d56c4;color:#fff;border-radius:10px;padding:18px 22px;margin-bottom:14px}
.qhead .top{display:flex;align-items:center;gap:10px;margin-bottom:10px;font-size:9.5pt}
.qhead .lg{background:#fff;color:#d92f3a;font-weight:700;font-size:15pt;padding:2px 10px;border-radius:7px}
.qhead h1{background:none;padding:0;font-size:22pt;margin:0 0 8px}
.qhead p{margin:0 0 6px;font-size:10.5pt}
.qsub{color:#4b596e;margin:0 0 8px}
.q{break-inside:avoid;border:1px solid #cfd7e3;border-radius:8px;padding:10px 12px;margin:0 0 8px}
.l{font-weight:600}.req{color:#d92f3a}.h{color:#4b596e;font-size:9.5pt}
.o{display:grid;grid-template-columns:1fr 1fr;gap:3px 16px;margin-top:6px}
.o span{display:flex;gap:7px;align-items:flex-start}
.o span.altro{grid-column:1/-1}.o span.altro u{flex:1;border-bottom:1px solid #9aa6b8;text-decoration:none;margin-left:2px}
.box{flex:none;width:11px;height:11px;border:1.3px solid #0b1527;margin-top:3px}.rd{border-radius:50%}
.sc{display:flex;gap:10px;align-items:center;margin-top:8px;font-size:9.5pt;color:#4b596e}
.sc b{display:inline-flex;width:28px;height:24px;border:1.3px solid #0b1527;border-radius:5px;align-items:center;justify-content:center;color:#0b1527}
.line{border-bottom:1px solid #9aa6b8;height:22px}
.pitch{border-left:4px solid #d92f3a;background:#f4f6f9;padding:8px 12px;margin:0 0 8px;border-radius:0 8px 8px 0;break-inside:avoid}
.pitch ul{margin:4px 0 0;padding-left:18px}
.leg{font-size:9.5pt;color:#4b596e;margin:0 0 10px}
.end{margin-top:14px;text-align:center;font-weight:600;color:#1d56c4}
.qhead{display:flex;gap:16px;align-items:center}.qhead .txt{flex:1}
.qhead .qr{flex:none;background:#fff;border-radius:8px;padding:6px;text-align:center;color:#0b1527;font-size:8pt;font-weight:600;width:112px}
.qhead .qr img{width:100px;height:100px;display:block}
.flyer{height:262mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center;border:3px solid #1d56c4;border-radius:16px;padding:16mm 14mm}
.flyer .lg{background:#d92f3a;color:#fff;font-weight:700;font-size:26pt;padding:4px 18px;border-radius:12px}
.flyer h1{background:none;color:#1d56c4;font-size:30pt;padding:0;margin:8mm 0 4mm}
.flyer p{font-size:14pt;max-width:150mm;margin:0 auto 3mm}
.flyer img{width:95mm;height:95mm}
.flyer .scan{font-size:18pt;font-weight:700;color:#0b1527}
.flyer small{font-size:10pt;color:#4b596e;overflow-wrap:anywhere;max-width:170mm}
"""

PITCH = ('<div class="pitch"><b>VIVO Bracelet</b>, in breve:<ul>'
         '<li>riconosce da solo una caduta (impatto e immobilità)</li>'
         '<li>dà 10 secondi per annullare un falso allarme</li>'
         '<li>avvisa la famiglia anche se il battito cardiaco è anomalo</li>'
         "<li>manda l'allarme sul telefono, con il battito e lo stato della batteria</li>"
         '<li>ha un solo tasto SOS, niente menu da imparare</li></ul></div>')


def md_to_html(text):
    # python-markdown vuole una riga vuota prima di ogni elenco
    out = []
    for line in text.split('\n'):
        is_item = re.match(r'^(\s*[-*] |\d+\. )', line)
        if is_item and out and out[-1].strip() and not re.match(r'^(\s*[-*] |\d+\. )', out[-1]) and not out[-1].startswith('>'):
            out.append('')
        out.append(line)
    body = markdown.markdown('\n'.join(out), extensions=['tables', 'fenced_code'])
    return re.sub(r'\[((?:budget )?DA (?:VERIFICARE|FARE|DEFINIRE|COMPLETARE)[^\]]*)\]', r'<span class="tag">\1</span>', body)


def questionnaire_html():
    sections = json.loads((TOOLS / 'questionario.json').read_text())
    total = sum(len(s['q']) for s in sections)
    e = html.escape
    n = 0
    parts = []
    for s in sections:
        parts.append(f'<h2>{e(s["t"])}</h2>')
        if s.get('p'):
            parts.append(f'<p class="qsub">{e(s["p"])}</p>')
        if s.get('pitch'):
            parts.append(PITCH)
        for q in s['q']:
            n += 1
            if q['k'] in ('one', 'many'):
                cls = 'rd' if q['k'] == 'one' else ''
                opt = lambda o: (f'<span class="altro"><i class="box {cls}"></i>Altro:<u></u></span>' if o == 'Altro'
                                 else f'<span><i class="box {cls}"></i>{e(o)}</span>')
                body = '<div class="o">' + ''.join(opt(o) for o in q['o']) + '</div>'
            elif q['k'] == 'scale':
                body = f'<div class="sc">{e(q["e"][0])} ' + ''.join(f'<b>{v}</b>' for v in range(1, 6)) + f' {e(q["e"][1])}</div>'
            elif q['k'] == 'text':
                body = '<div class="line"></div>' * 3
            else:
                body = '<div class="line"></div>'
            req = ' <span class="req">*</span>' if q.get('req') else ''
            hint = f'<div class="h">{e(q["h"])}</div>' if q.get('h') else ''
            parts.append(f'<div class="q"><div class="l">{n}. {e(q["l"])}{req}</div>{hint}{body}</div>')
    qr = qr_src()
    qrbox = f'<div class="qr"><img src="{qr}" alt="QR code del questionario">Rispondi dal telefono</div>' if qr else ''
    head = ('<div class="qhead"><div class="txt"><div class="top"><span class="lg">VIVO</span><span>Bracelet · progetto HackerSGen 2026</span></div>'
            '<h1>Ci aiuti a capire se VIVO serve davvero?</h1>'
            "<p>Stiamo sviluppando un braccialetto che riconosce da solo le cadute degli anziani e avvisa subito la famiglia sul telefono. "
            "Le tue risposte ci dicono cosa conta per te, cosa usi oggi e quanto saresti disposto a spendere.</p>"
            f'<p><b>{total} domande</b>, circa 5 minuti · Risposte <b>anonime</b> · Le domande con <b>*</b> sono obbligatorie</p></div>{qrbox}</div>'
            '<p class="leg">○ = una sola risposta &nbsp;·&nbsp; □ = puoi segnare più risposte &nbsp;·&nbsp; per le scale da 1 a 5 cerchia un numero</p>')
    end = '<p class="end">Grazie! Il tuo aiuto ci serve a costruire un braccialetto che le famiglie vogliano davvero usare.</p>'
    return head + ''.join(parts) + end


def flyer_html():
    return ('<div class="flyer"><div><span class="lg">VIVO</span>'
            '<h1>Ci aiuti con 5 minuti?</h1>'
            '<p>Siamo un gruppo di ragazzi salentini e stiamo creando <b>VIVO</b>, un braccialetto che riconosce da solo '
            'le cadute degli anziani e avvisa subito la famiglia sul telefono.</p>'
            '<p>Rispondi al nostro questionario: è <b>anonimo</b> e ci aiuta a capire se VIVO serve davvero.</p></div>'
            f'<div><img src="{qr_src()}" alt="QR code del questionario"><div class="scan">Inquadra il codice con la fotocamera del telefono</div></div>'
            f'<small>Oppure apri: {html.escape(LINK)}<br>VIVO Bracelet · progetto presentato a HackerSGen 2026</small></div>')


def page(title, body):
    return f'<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>{title}</title>{FONT}<style>{CSS}</style></head><body>{body}</body></html>'


def inline_images(body, base):
    # le immagini con percorso relativo diventano data URI, così finiscono dentro il PDF
    def sub(m):
        f = base / m.group(1)
        if not f.exists():
            return m.group(0)
        mime = 'image/png' if f.suffix == '.png' else 'image/jpeg'
        return f'src="data:{mime};base64,' + base64.b64encode(f.read_bytes()).decode() + '"'
    return re.sub(r'src="(?!data:|https?:)([^"]+)"', sub, body)


def questionnaire_md():
    sections = json.loads((TOOLS / 'questionario.json').read_text())
    md = ['# VIVO Bracelet: questionario di analisi di mercato', '',
          '> Testo del questionario, generato da `documenti/strumenti/genera_pdf.py`. Per cambiare le domande modificare '
          '`documenti/strumenti/questionario.json` e rigenerare.',
          '> ○ = una sola risposta · □ = più risposte · * = obbligatoria · "Altro" lascia scrivere una risposta libera', '']
    n = 0
    for s in sections:
        md += [f'## {s["t"]}', '']
        if s.get('p'):
            md += [s['p'], '']
        if s.get('pitch'):
            md += ['**VIVO Bracelet, in breve:** riconosce da solo una caduta; dà 10 secondi per annullare un falso allarme; '
                   'avvisa la famiglia anche se il battito cardiaco è anomalo; manda l\'allarme sul telefono con battito e batteria; '
                   'ha un solo tasto SOS.', '']
        for q in s['q']:
            n += 1
            md.append(f'**{n}. {q["l"]}{" \\*" if q.get("req") else ""}**' + (f'  \n_{q["h"]}_' if q.get('h') else ''))
            md.append('')
            if q.get('o'):
                mark = '○' if q['k'] == 'one' else '□'
                md += [f'- {mark} ' + ('Altro: ______' if o == 'Altro' else o) for o in q['o']]
            elif q['k'] == 'scale':
                md.append(f'Scala da 1 ("{q["e"][0]}") a 5 ("{q["e"][1]}")')
            else:
                md.append('Risposta libera')
            md.append('')
    (DOC / 'mercato' / 'questionario.md').write_text('\n'.join(md))


def main():
    questionnaire_md()
    read = lambda p: (DOC / p).read_text()
    stato = md_to_html(read('progetto/stato-e-roadmap.md'))
    analisi = md_to_html(read('mercato/analisi-salento.md'))
    contatti = md_to_html(read('mercato/contatti.md'))
    quest = questionnaire_html()
    mesi = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']
    oggi = datetime.date.today()
    cover = ('<div class="cover"><div><span class="logo">VIVO</span>'
             '<h1>VIVO Bracelet<br>Dossier di progetto</h1>'
             '<p>Il braccialetto che riconosce le cadute degli anziani e avvisa subito la famiglia.</p></div>'
             '<div><ol><li>Stato del progetto e prossimi passi</li><li>Analisi di mercato in Salento</li>'
             '<li>Contatti per l\'indagine</li><li>Questionario da stampare</li></ol></div>'
             f'<small>Progetto presentato a HackerSGen 2026 · aggiornato al {oggi.day} {mesi[oggi.month - 1]} {oggi.year}</small></div>')
    dossier = (cover + f'<div class="part">{stato}</div><div class="part">{analisi}</div>'
               f'<div class="part">{contatti}</div><div class="part">{quest}</div>')
    jobs = {
        DOC / 'VIVO-Bracelet-Dossier.pdf': page('VIVO Bracelet: dossier di progetto', dossier),
        DOC / 'pdf' / 'Kit-Social-VIVO.pdf': page('Kit social VIVO Bracelet',
            inline_images(md_to_html(read('social/kit-social.md')), DOC / 'social')),
        DOC / 'pdf' / 'Volantino-QR-Questionario-VIVO.pdf': page('Volantino questionario VIVO', flyer_html()),
        DOC / 'pdf' / 'Questionario-VIVO-Bracelet.pdf': page('Questionario VIVO Bracelet', quest),
        DOC / 'pdf' / 'Analisi-Salento-e-Questionario-VIVO.pdf': page('Analisi Salento e questionario VIVO',
            analisi + '<div class="part">' + contatti + '</div><div class="part">' + quest + '</div>'),
        DOC / 'pdf' / 'Analisi-Salento-VIVO.pdf': page('Analisi Salento VIVO', analisi + '<div class="part">' + contatti + '</div>'),
    }
    with tempfile.TemporaryDirectory() as tmp:
        pairs = []
        for i, (out, doc) in enumerate(jobs.items()):
            src = pathlib.Path(tmp) / f'{i}.html'
            src.write_text(doc)
            pairs.append([src.as_uri(), str(out)])
        script = """
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [u,o] of JSON.parse(process.argv[1])){await p.goto(u,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true});console.log('creato',o);}
await b.close();})();"""
        subprocess.run(['node', '-e', script, json.dumps(pairs)], check=True)


if __name__ == '__main__':
    main()
