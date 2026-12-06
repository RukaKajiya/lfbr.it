# Genera le pagine /guide/ di lfbr.it. Uso: python3 _tools/build_guide.py .
import os, sys, html
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
AGG = 'dicembre 2026'

NT = 'https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:'
G = []  # (slug, titolo, descrizione, tempo, corpo_html, fonti[(titolo,url)])

G.append(('registro-attivita-sportive',
 'RASD: cos’è il Registro nazionale delle attività sportive dilettantistiche',
 'Cos’è il RASD che ha sostituito il registro CONI, a cosa serve, come ci si iscrive tramite l’ente di affiliazione e cosa controllare ogni anno.',
 5, '''
<p>Chi segue un’associazione sportiva da qualche anno ricorda il “registro CONI”. Dal 2022 il suo posto è stato preso dal <strong>Registro nazionale delle attività sportive dilettantistiche</strong>, chiamato in breve RASD o RAS. È uno strumento poco visibile ma importante: da lì passano quasi tutte le agevolazioni riservate allo sport dilettantistico.</p>

<h2>Cos’è e chi lo gestisce</h2>
<p>Il Registro è stato istituito dal decreto legislativo 28 febbraio 2021, n. 39, presso il Dipartimento per lo Sport della Presidenza del Consiglio, ed è attivo dal 31 agosto 2022. Per gestirlo il Dipartimento si avvale della società pubblica Sport e Salute. Il decreto stabilisce che il nuovo registro sostituisce a tutti gli effetti quello che prima era tenuto dal CONI.</p>
<p>L’iscrizione serve a <strong>certificare la natura dilettantistica</strong> dell’attività svolta da associazioni e società sportive. In altre parole è il “documento d’identità” sportivo dell’associazione.</p>

<h2>A cosa serve essere iscritti</h2>
<p>Senza iscrizione un’associazione resta un’associazione qualsiasi, ma perde l’accesso a ciò che la legge riserva agli enti sportivi dilettantistici. Per esempio:</p>
<ul>
<li>i regimi fiscali e contributivi agevolati previsti per lo sport dilettantistico;</li>
<li>molti bandi e contributi pubblici per lo sport, che chiedono l’iscrizione tra i requisiti.</li>
</ul>

<h2>Come ci si iscrive</h2>
<p>L’associazione non si iscrive da sola: passa attraverso il proprio <strong>organismo affiliante</strong>, cioè la federazione sportiva nazionale, la disciplina sportiva associata o l’ente di promozione sportiva a cui è affiliata. L’organismo controlla i documenti caricati e trasmette la domanda; il riconoscimento ai fini sportivi resta di sua competenza, mentre il Registro certifica la natura dilettantistica.</p>
<p>Di solito servono atto costitutivo e statuto conformi alla riforma dello sport (decreto legislativo 36/2021), i dati del legale rappresentante e del consiglio direttivo e il codice fiscale dell’ente. Le domande incomplete vengono rigettate: il Dipartimento pubblica periodicamente gli elenchi delle domande respinte perché non sono state integrate nei tempi richiesti.</p>

<h2>Cosa controllare ogni anno</h2>
<ul>
<li>che il rinnovo dell’affiliazione sia stato fatto, perché l’iscrizione segue l’affiliazione;</li>
<li>che i dati del legale rappresentante e del consiglio direttivo siano aggiornati dopo ogni assemblea elettiva;</li>
<li>che lo statuto caricato sia quello in vigore, soprattutto dopo modifiche;</li>
<li>che le richieste di integrazione arrivate tramite la piattaforma ricevano risposta entro il termine indicato.</li>
</ul>
<p>Il modo più semplice per non sbagliare è chiedere al proprio comitato provinciale o regionale dell’ente di affiliazione: sono loro a seguire la pratica e spesso organizzano incontri gratuiti per i dirigenti.</p>
''', [
 ('Decreto legislativo 28 febbraio 2021, n. 39 (Normattiva)', NT + 'decreto.legislativo:2021-02-28;39'),
 ('Decreto legislativo 28 febbraio 2021, n. 36 (Normattiva)', NT + 'decreto.legislativo:2021-02-28;36'),
 ('Dipartimento per lo Sport — Presidenza del Consiglio dei Ministri', 'https://www.sport.governo.it/'),
]))

G.append(('contributi-pubblici-sito',
 'Contributi pubblici: cosa deve pubblicare un’associazione sportiva sul sito entro il 30 giugno',
 'L’obbligo di trasparenza della legge 124/2017 per le associazioni: quando scatta, cosa pubblicare, la scadenza del 30 giugno e le sanzioni.',
 5, '''
<p>Molte associazioni sportive ricevono aiuti dal Comune o dalla Regione: un contributo per un torneo, l’uso gratuito della palestra, un bando per l’attività giovanile. Pochi sanno che, oltre una certa cifra, la legge chiede di renderli pubblici <strong>sul proprio sito internet</strong>. È uno dei pochi casi in cui avere un sito è, di fatto, un obbligo.</p>

<h2>Da dove nasce l’obbligo</h2>
<p>La regola è nella legge 4 agosto 2017, n. 124 (articolo 1, commi 125 e seguenti), modificata più volte, l’ultima nel 2019. Riguarda associazioni, fondazioni e Onlus, e quindi anche le associazioni sportive dilettantistiche.</p>

<h2>Quando scatta</h2>
<p>L’obbligo riguarda chi, nell’anno precedente, ha ricevuto da pubbliche amministrazioni <strong>sovvenzioni, sussidi, vantaggi, contributi o aiuti, in denaro o in natura</strong>, per un totale pari o superiore a <strong>10.000 euro</strong>. Conta la somma di tutto ciò che è stato incassato nell’anno: due contributi da 6.000 euro, anche da enti diversi, fanno superare la soglia.</p>
<p>Restano fuori i pagamenti che hanno natura di corrispettivo (per esempio un servizio venduto al Comune), di retribuzione o di risarcimento, e gli aiuti di carattere generale rivolti a tutti. Nei casi dubbi molte federazioni consigliano di includere l’importo nel calcolo, per prudenza.</p>

<h2>Cosa pubblicare e dove</h2>
<p>Entro il <strong>30 giugno</strong> di ogni anno, per i contributi incassati nell’anno prima. Le associazioni che non redigono la nota integrativa del bilancio pubblicano le informazioni sul proprio sito, in modo liberamente accessibile, oppure, se non hanno un sito, sui portali digitali delle associazioni di categoria a cui aderiscono.</p>
<p>Una tabella semplice è sufficiente, con una riga per ogni contributo:</p>
<ul>
<li>nome e codice fiscale dell’ente pubblico che ha erogato;</li>
<li>somma incassata;</li>
<li>data dell’incasso;</li>
<li>causale (per esempio “contributo attività giovanile stagione 2025/26”).</li>
</ul>
<p>Conviene una pagina dedicata, per esempio “Trasparenza”, raggiungibile dal menu o dal piè di pagina, da aggiornare ogni anno senza cancellare gli anni precedenti.</p>

<h2>Cosa si rischia</h2>
<p>La legge prevede, per chi non pubblica, una sanzione pari all’1% degli importi ricevuti, con un minimo di 2.000 euro, e l’obbligo di mettersi in regola. Se l’associazione non pubblica entro 90 giorni dalla contestazione, deve restituire per intero le somme ricevute. Per un contributo pubblico è un rischio che non vale la pena correre.</p>
<p>Nel 2025 il legislatore ha approvato il nuovo Codice degli incentivi (decreto legislativo 184/2025), che riordina gli aiuti pubblici: prima di ogni scadenza è bene verificare con il proprio commercialista o con l’ente di affiliazione se ci sono novità.</p>
''', [
 ('Legge 4 agosto 2017, n. 124, art. 1, commi 125–129 (Normattiva)', NT + 'legge:2017-08-04;124'),
 ('Federazione Italiana Pallavolo — Obbligo di pubblicazione dei contributi pubblici (PDF)', 'https://www.federvolley.it/sites/default/files/news/allegati/Obbligo%20pubblicazione%20contributi%20pubblici%20entro%20il%201%20luglio%202024.pdf'),
 ('Gazzetta Ufficiale — Codice degli incentivi (D.Lgs. 184/2025)', 'https://www.gazzettaufficiale.it/sommario/codici/codiceIncentivi'),
]))

G.append(('detrazioni-sport-donazioni',
 'Detrazioni fiscali per lo sport: quote dei ragazzi e donazioni alle associazioni',
 'Le due detrazioni del 19% legate alle ASD: le quote sportive dei figli tra 5 e 18 anni e le donazioni alle associazioni. Limiti, pagamenti tracciabili e ricevute.',
 5, '''
<p>Ogni anno, quando arriva il 730, i genitori chiedono alla segreteria la ricevuta della quota d’iscrizione. Conoscere le regole aiuta l’associazione a preparare ricevute corrette e a spiegare ai sostenitori che una donazione può costare meno di quanto sembra.</p>

<h2>1. Le quote sportive dei ragazzi</h2>
<p>L’articolo 15 del Testo unico delle imposte sui redditi (lettera i-quinquies) prevede una detrazione del <strong>19%</strong> per le spese di iscrizione annuale e abbonamento dei ragazzi <strong>tra 5 e 18 anni</strong> ad associazioni sportive, palestre, piscine e altri impianti per lo sport dilettantistico.</p>
<ul>
<li>la spesa massima su cui calcolarla è di <strong>210 euro per ogni ragazzo</strong>, quindi lo sconto massimo è di circa 40 euro;</li>
<li>vale per tutto l’anno in cui il ragazzo compie 5 o 18 anni;</li>
<li>spetta per intero fino a 120.000 euro di reddito complessivo e poi si riduce, fino ad azzerarsi a 240.000 euro;</li>
<li>il pagamento deve essere <strong>tracciabile</strong>: bonifico, carta, bancomat, app di pagamento. In contanti la detrazione non spetta.</li>
</ul>
<p>La ricevuta deve permettere di capire chi ha pagato, per chi e per cosa: nome e sede dell’associazione, causale (iscrizione o abbonamento), attività sportiva svolta, importo pagato, dati del ragazzo e codice fiscale di chi paga.</p>

<h2>2. Le donazioni all’associazione</h2>
<p>Chi fa una donazione in denaro a un’associazione o società sportiva dilettantistica può detrarre il <strong>19%</strong> della somma, su un massimo di <strong>1.500 euro l’anno</strong> (lettera i-ter dello stesso articolo). Chi dona 100 euro ne recupera quindi 19 nella dichiarazione.</p>
<ul>
<li>la donazione deve essere spontanea: una quota obbligatoria o il pagamento di un servizio non sono donazioni;</li>
<li>anche qui serve un pagamento tracciabile;</li>
<li>conviene usare una causale chiara, per esempio “Erogazione liberale a favore di ASD …”, e rilasciare una ricevuta.</li>
</ul>
<p>Le detrazioni si sommano ad altre agevolazioni del contribuente, ma negli ultimi anni la legge ha introdotto limiti complessivi per i redditi più alti: chi ha redditi elevati deve verificare con il proprio CAF o commercialista quanto può effettivamente detrarre.</p>

<h2>Come aiutare soci e famiglie</h2>
<ul>
<li>chiedi le quote con bonifico o POS invece che in contanti;</li>
<li>prepara un modello di ricevuta già completo dei dati richiesti;</li>
<li>indica sul sito IBAN e causale per le donazioni, con un pulsante per copiarli;</li>
<li>a fine anno invia ai genitori un promemoria con le ricevute da conservare.</li>
</ul>
''', [
 ('Testo unico delle imposte sui redditi (DPR 917/1986), art. 15 (Normattiva)', NT + 'presidente.repubblica:decreto:1986-12-22;917'),
 ('Agenzia delle Entrate — Detrazioni e pagamenti tracciabili', 'https://www.agenziaentrate.gov.it/portale/web/guest/schede/dichiarazioni/730-precompilata'),
 ('Legge 27 dicembre 2019, n. 160, art. 1, comma 679 (pagamenti tracciabili) (Normattiva)', NT + 'legge:2019-12-27;160'),
]))

G.append(('foto-ragazzi-privacy',
 'Foto dei ragazzi sul sito e sui social: cosa dice il Garante della privacy',
 'Come pubblicare foto di bambini e ragazzi della società sportiva rispettando le regole: consenso di entrambi i genitori, consensi separati, niente ricatti sull’iscrizione.',
 5, '''
<p>Le foto delle partite, dei tornei e delle feste sono il cuore dei social di ogni associazione. Quando nelle foto ci sono bambini e ragazzi, però, pubblicarle è un trattamento di dati personali e servono alcune attenzioni. Un provvedimento recente del Garante per la protezione dei dati personali aiuta a capire dove passa il confine.</p>

<h2>Il caso: un asilo sanzionato per 10.000 euro</h2>
<p>Con un provvedimento del 10 luglio 2025 il Garante ha sanzionato un asilo nido che pubblicava foto dei bambini sul proprio sito, sui social e su Google Maps per promuovere la propria attività. Il caso non riguarda una società sportiva, ma i principi valgono per chiunque pubblichi immagini di minori. Il Garante ha ritenuto il consenso dei genitori non valido per tre motivi.</p>
<ul>
<li><strong>Non era libero</strong>: il modulo legava il rifiuto alle foto all’impossibilità di frequentare il servizio.</li>
<li><strong>Non era specifico</strong>: un’unica firma copriva usi diversi, e il modulo non spiegava dove sarebbero finite le immagini.</li>
<li><strong>Era firmato da un solo genitore</strong>: per diffondere online le foto di un minore serve il consenso di entrambi.</li>
</ul>
<p>Il Garante ha aggiunto che anche il consenso dei genitori ha un limite: l’interesse del bambino. Alcune immagini non vanno pubblicate comunque.</p>

<h2>Cosa significa per una società sportiva</h2>
<ul>
<li><strong>Il consenso alle foto non può essere una condizione per iscriversi.</strong> Il modulo d’iscrizione deve funzionare anche se il genitore dice no alle foto.</li>
<li><strong>Consensi separati per usi diversi</strong>: sito, social, giornale locale, cartelloni dello sponsor. Il genitore deve poter scegliere ciascuno.</li>
<li><strong>Firme di entrambi i genitori</strong> per la pubblicazione online.</li>
<li><strong>Informativa chiara</strong>: dove saranno pubblicate le foto, per quanto tempo, come chiedere di toglierle.</li>
<li><strong>Revoca semplice</strong>: chi cambia idea deve poter chiedere la rimozione con una mail, e la foto va tolta.</li>
<li><strong>Un elenco interno</strong> dei ragazzi senza consenso, a disposizione di chi gestisce i social, così da evitare errori.</li>
</ul>

<h2>Buone abitudini quando si pubblica</h2>
<ul>
<li>preferisci foto di gruppo o d’azione a primi piani riconoscibili;</li>
<li>evita di scrivere nome e cognome dei ragazzi nelle didascalie;</li>
<li>non pubblicare momenti privati, come gli spogliatoi, né foto che possano mettere un ragazzo in imbarazzo;</li>
<li>non indicare in anticipo orari e luoghi dove si trovano i più piccoli, se non ai genitori;</li>
<li>se nella foto c’è un ragazzo senza consenso, scegli un’altra foto invece di sperare che nessuno se ne accorga.</li>
</ul>
<p>Queste regole riguardano anche il sito: una galleria fotografica fatta bene è uno dei contenuti più apprezzati dalle famiglie, purché ogni immagine abbia alle spalle un consenso valido.</p>
''', [
 ('Garante privacy — Provvedimento del 10 luglio 2025, doc. web 10162731', 'https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10162731'),
 ('Regolamento (UE) 2016/679 — GDPR (EUR-Lex)', 'https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:32016R0679'),
 ('Garante per la protezione dei dati personali', 'https://www.garanteprivacy.it/'),
]))

G.append(('gara-ciclistica-autorizzazioni',
 'Organizzare una gara ciclistica su strada: autorizzazioni, tempi e scorta',
 'Chi autorizza una gara ciclistica su strada, con quanti giorni di anticipo chiederlo, assicurazione obbligatoria e scorta tecnica secondo l’articolo 9 del Codice della strada.',
 6, '''
<p>Una gara o una granfondo su strada è la festa più grande dell’anno per un gruppo ciclistico, ma anche la più impegnativa da preparare. La base di tutto è l’<strong>articolo 9 del Codice della strada</strong>, che regola le competizioni sportive sulle strade pubbliche. Ecco come leggerlo in pratica.</p>

<h2>Chi rilascia l’autorizzazione</h2>
<p>Per le gare ciclistiche e atletiche dipende dal percorso:</p>
<ul>
<li><strong>un solo comune</strong>: autorizza il Comune;</li>
<li><strong>più comuni</strong>: autorizza la Regione (nelle province autonome, Trento o Bolzano). Molte regioni hanno delegato questa funzione alle province, quindi spesso la domanda va presentata in Provincia;</li>
<li><strong>più regioni</strong>: decide la regione di partenza d’intesa con le altre, che devono dare il nulla osta entro venti giorni prima della gara.</li>
</ul>

<h2>Con quanto anticipo</h2>
<p>Il Codice fissa termini minimi: almeno <strong>15 giorni</strong> prima per le gare di competenza del sindaco e almeno <strong>30 giorni</strong> per le altre. Sono minimi di legge: gli enti possono chiedere tempi più lunghi per istruire la pratica. Per esempio il modulo della Provincia di Forlì-Cesena chiede di presentare la domanda almeno 45 giorni prima e archivia quelle arrivate in ritardo. Prima di fissare la data conviene telefonare all’ufficio competente.</p>

<h2>Assicurazione obbligatoria</h2>
<p>Per tutte le competizioni su strada l’autorizzazione è subordinata a una polizza di <strong>responsabilità civile</strong> stipulata dagli organizzatori. La polizza deve coprire anche i danni causati alla strada e alle sue attrezzature. Spesso l’ente di affiliazione offre polizze già pensate per gli eventi.</p>

<h2>La scorta</h2>
<p>Quando la sicurezza lo richiede, l’autorizzazione può imporre una scorta. Può essere fatta dalla polizia o, al suo posto o in aiuto, da una <strong>scorta tecnica</strong> di personale abilitato. Requisiti, abilitazione e dotazioni della scorta tecnica sono stabiliti da un disciplinare del Ministero delle infrastrutture e del Ministero dell’interno; l’abilitazione la rilascia il Ministero dell’interno. Le prefetture pubblicano circolari con le istruzioni aggiornate.</p>

<h2>Una lista di controllo</h2>
<ul>
<li>percorso definitivo con mappa, chilometri e strade attraversate;</li>
<li>approvazione della gara da parte della federazione o dell’ente di promozione a cui il gruppo è affiliato;</li>
<li>domanda all’ente competente nei tempi richiesti, con i moduli locali;</li>
<li>polizza di responsabilità civile;</li>
<li>scorta (polizia o tecnica) e volontari agli incroci;</li>
<li>assistenza sanitaria e ambulanza, secondo il regolamento della disciplina;</li>
<li>comunicazione ai residenti delle strade chiuse o rallentate.</li>
</ul>
<p>Un buon sito aiuta anche qui: pagina dell’evento con percorso, orari di passaggio e strade interessate, così residenti e partecipanti trovano tutto in un posto. Nella demo <a href="/ciclismo/#granfondo">LFBR Bike</a> c’è un esempio di pagina per una granfondo.</p>
''', [
 ('Codice della strada, art. 9 — Competizioni sportive su strada (ACI)', 'https://aci.gov.it/codice-della-strada/art-9/'),
 ('Prefettura / Provincia di Forlì-Cesena — Modello di domanda per competizioni su strada (PDF)', 'https://prefettura.interno.gov.it/sites/default/files/44/2024-02/modello_di_domanda.pdf'),
 ('Ministero dell’interno — Circolare sul disciplinare delle scorte tecniche alle gare ciclistiche (PDF)', 'https://prefettura.interno.gov.it/sites/default/files/2024-05/2024.03.21%20-%20Circolare%20disciplinare%20Gare%20ciclistiche%202024_0.pdf'),
]))

CSS = '''
:root{--bg:#0f1115;--card:#171a21;--ink:#f2f3f5;--muted:#aab0ba;--acc:#7cf2b4;--line:#262a33}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.75}
a{color:var(--acc)}
.top{max-width:1150px;margin:auto;display:flex;justify-content:space-between;align-items:center;padding:1.3rem 1.25rem}
.logo{font-family:"Space Grotesk",sans-serif;font-weight:700;font-size:1.4rem;text-decoration:none;color:var(--ink)}
.logo span{color:var(--acc)}
.top nav{display:flex;gap:1.3rem;font-size:.9rem}
.top nav a{color:var(--muted);text-decoration:none}.top nav a:hover{color:var(--ink)}
.wrap{max-width:740px;margin:auto;padding:1.5rem 1.25rem 4rem}
.crumb{font-size:.85rem;color:var(--muted)}.crumb a{color:var(--muted)}
h1{font-family:"Space Grotesk",sans-serif;font-size:clamp(1.9rem,4.5vw,2.7rem);line-height:1.12;letter-spacing:-.02em;margin:1rem 0 .8rem}
.meta{color:var(--muted);font-size:.88rem;margin-bottom:2rem}
article h2{font-family:"Space Grotesk",sans-serif;font-size:1.35rem;margin:2.2rem 0 .6rem}
article p,article li{color:#cfd3da}
article p{margin-bottom:1rem}
article ul{padding-left:1.3rem;margin-bottom:1rem}
article li{margin-bottom:.35rem}
article strong{color:var(--ink)}
.box{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:1.2rem 1.3rem;margin-top:2.5rem}
.box h2{font-family:"Space Grotesk",sans-serif;font-size:1.1rem;margin-bottom:.6rem}
.box ul{padding-left:1.2rem}.box li{margin-bottom:.4rem;color:var(--muted);font-size:.93rem}
.note{color:var(--muted);font-size:.85rem;margin-top:1.5rem}
.more{margin-top:2.5rem}
.more h2{font-family:"Space Grotesk",sans-serif;font-size:1.1rem;margin-bottom:.8rem}
.list{display:grid;gap:.8rem}
.item{display:block;text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:1.1rem 1.2rem;transition:border-color .2s}
.item:hover{border-color:var(--acc)}
.item b{display:block;color:var(--ink);font-family:"Space Grotesk",sans-serif;font-size:1.08rem;line-height:1.3}
.item span{display:block;color:var(--muted);font-size:.9rem;margin-top:.3rem;line-height:1.5}
.item small{color:var(--acc);font-size:.78rem}
footer{color:var(--muted);font-size:.85rem;text-align:center;padding:2.5rem 1.25rem}
footer a{color:var(--muted)}
'''

def head(title, desc, canon):
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — LFBR</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<link rel="stylesheet" href="/fonts/fonts.css">
<style>{CSS}</style>
</head>
<body>
<header class="top"><a class="logo" href="/">LFBR<span>.</span></a><nav><a href="/#esempi">Progetti</a><a href="/guide/">Guide</a><a href="/#chi-sono">Chi sono</a></nav></header>
'''

FOOT = '''<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="/privacy.html">Privacy</a></footer>
</body>
</html>
'''

def item(g, pre=''):
    s, t, d, m, *_ = g
    return f'<a class="item" href="{pre}{s}.html"><small>{m} min di lettura</small><b>{html.escape(t)}</b><span>{html.escape(d)}</span></a>'

os.makedirs(os.path.join(ROOT, 'guide'), exist_ok=True)
for i, g in enumerate(G):
    s, t, d, m, body, src = g
    others = [x for x in G if x[0] != s][:3]
    page = head(t, d, f'https://lfbr.it/guide/{s}.html') + f'''<main class="wrap">
<p class="crumb"><a href="/guide/">Guide per associazioni sportive</a></p>
<h1>{html.escape(t)}</h1>
<p class="meta">Di Luca Fabbri · aggiornata a {AGG} · {m} minuti di lettura</p>
<article>{body}</article>
<section class="box"><h2>Fonti ufficiali</h2><ul>
{''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(n)}</a></li>' for n, u in src)}
</ul></section>
<p class="note">Questa guida riassume norme e indicazioni ufficiali in modo semplice e non sostituisce il parere di un commercialista, di un consulente o del tuo ente di affiliazione. Le regole cambiano: controlla sempre le fonti linkate prima di una scadenza.</p>
<section class="more"><h2>Altre guide</h2><div class="list">{''.join(item(x) for x in others)}</div></section>
</main>
''' + FOOT
    open(os.path.join(ROOT, 'guide', s + '.html'), 'w').write(page)

idx = head('Guide per associazioni sportive', 'Guide pratiche per chi gestisce un’associazione sportiva dilettantistica: registro RASD, trasparenza, detrazioni, privacy delle foto e gare su strada, con fonti ufficiali.', 'https://lfbr.it/guide/') + f'''<main class="wrap">
<h1>Guide per associazioni sportive</h1>
<p class="meta">Aggiornate a {AGG}</p>
<article><p>Chi gestisce una società sportiva dilettantistica lo fa quasi sempre da volontario, nel tempo libero, e si trova davanti scadenze e regole scritte in linguaggio da addetti ai lavori. Queste guide le spiegano in modo semplice, partendo sempre dalle fonti ufficiali: leggi, Agenzia delle Entrate, CONI, Garante della privacy. In fondo a ogni guida trovi i link per controllare di persona.</p></article>
<div class="list">{''.join(item(g) for g in G)}</div>
<p class="note">Le guide hanno scopo informativo e non sostituiscono il parere di un professionista o del tuo ente di affiliazione.</p>
</main>
''' + FOOT
open(os.path.join(ROOT, 'guide', 'index.html'), 'w').write(idx)

# sitemap: home + guide
sm = open(os.path.join(ROOT, 'sitemap.xml')).read()
for path in ['guide/'] + [f'guide/{g[0]}.html' for g in G]:
    loc = f'<url><loc>https://lfbr.it/{path}</loc></url>'
    if loc not in sm:
        sm = sm.replace('</urlset>', loc + '\n</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
print('guide:', len(G))
