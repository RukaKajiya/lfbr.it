import sys,os,re
sys.path.insert(0,os.path.dirname(__file__))
from i18n_switcher import switcher,CSS,SAVE,REDIR,hreflang
R=sys.argv[1]
def rd(p):return open(os.path.join(R,p),encoding='utf-8').read()
def wr(p,s):
    os.makedirs(os.path.dirname(os.path.join(R,p)) or R,exist_ok=True);open(os.path.join(R,p),'w',encoding='utf-8').write(s)
def rep(s,o,n,cnt=1):
    assert o in s,("MISSING",o[:80]);return s.replace(o,n) if cnt==0 else s.replace(o,n,cnt)

# ---------- 1. inject into Italian pages (idempotent) ----------
def inject_it(page,navmark,navnew):
    s=rd(page or 'index.html')
    if 'class="langs"' in s:return s
    s=rep(s,'</head>',f'{hreflang(page)}<style>{CSS}</style>{REDIR}</head>')
    s=rep(s,navmark,navnew.replace('§',switcher('it',page)))
    s=rep(s,'</body>',SAVE+'</body>')
    wr(page or 'index.html',s);return s
it_index=inject_it('','<div class="navr"><a class="nl" href="#esempi">Esempi</a><a class="nl" href="#chi-sono">Chi sono</a><a class="c" href="#contatti">Contattami</a></div>',
 '<div class="navr"><a class="nl" href="#esempi">Esempi</a><a class="nl" href="#chi-sono">Chi sono</a>§<a class="c" href="#contatti">Contattami</a></div>')
it_grazie=inject_it('grazie.html','<div class="box">','<div class="box">§'.replace('§','<div style="display:flex;justify-content:center;margin-bottom:1.5rem">§</div>'))
it_priv=inject_it('privacy.html','<nav><a href="/">LFBR<span>.</span></a></nav>','<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/">LFBR<span>.</span></a>§</nav>')

def localize(s,lang,page,pairs):
    s=s.replace(switcher('it',page),switcher(lang,page))
    s=s.replace(REDIR,'')
    s=rep(s,'<html lang="it">',f'<html lang="{lang}">')
    for pr in pairs:
        s=rep(s,pr[0],pr[1],0 if len(pr)>2 else 1)
    return s

DEMOS=['pizzeria/','parrucchiere/gestione/','parrucchiere/','bnb/','edilizia/','palestra/gestione/','palestra/','dentista/','officina/','negozio/','associazione/']
def demo_links(s):
    for d in DEMOS:s=s.replace(f'href="{d}"',f'href="../{d}"')
    return s

# ---------- 2. translations ----------
T={}
T['en']={'index':[
('<title>LFBR — Siti web per attività locali · Provincia di Ravenna</title>','<title>LFBR — Websites for local businesses · Ravenna, Italy</title>'),
('content="Siti web veloci e curati per ristoranti, saloni, palestre, negozi e attività locali in provincia di Ravenna. Pronti in pochi giorni, con assistenza inclusa."','content="Fast, well-crafted websites for restaurants, salons, gyms, shops and local businesses. Ready in a few days, with support included. Based near Ravenna, Italy."'),
('<a class="logo" href="/">','<a class="logo" href="/en/">'),
('<a class="nl" href="#esempi">Esempi</a><a class="nl" href="#chi-sono">Chi sono</a>','<a class="nl" href="#esempi">Examples</a><a class="nl" href="#chi-sono">About me</a>'),
('<a class="c" href="#contatti">Contattami</a>','<a class="c" href="#contatti">Contact me</a>'),
('<b>●</b> Disponibile per nuovi progetti','<b>●</b> Available for new projects'),
('<h1>Siti web per <span>attività locali</span>, pronti in pochi giorni.</h1>','<h1>Websites for <span>local businesses</span>, ready in a few days.</h1>'),
('<p>Ristoranti, saloni, B&B e imprese: un sito veloce, bello su smartphone e facile da trovare su Google. Ci penso io dalla A alla Z, anche dopo la consegna.</p>','<p>Restaurants, salons, B&Bs and small companies: a fast website that looks great on phones and is easy to find on Google. I take care of everything, from A to Z, even after launch.</p>'),
('<a class="btn" href="#esempi">Guarda gli esempi</a><a class="btn g" href="#contatti">Parliamone</a>','<a class="btn" href="#esempi">See the examples</a><a class="btn g" href="#contatti">Let\'s talk</a>'),
('<h2>Siti di esempio</h2>','<h2>Example websites</h2>'),
('Nove progetti dimostrativi, con attività inventate, per farti vedere cosa posso realizzare per la tua. Aprili anche dal telefono.','Nine demo projects for made-up businesses, to show you what I can build for yours. Try them on your phone too. The demo sites are in Italian.'),
('<span class="tag">Include gestionale</span>','<span class="tag">Includes admin panel</span>','all'),('>Vedi il sito →</a>','>See the website →</a>','all'),('>Apri il gestionale →</a>','>Open the admin panel →</a>','all'),
('<div>Pizzeria<small>Menù a schede, orari, prenotazione WhatsApp</small></div>','<div>Pizzeria<small>Tabbed menu, opening hours, WhatsApp booking</small></div>'),
('<div>Parrucchiere ed estetica<small>Sito con prenotazioni + gestionale per il salone: agenda, clienti, statistiche</small></div>','<div>Hair & beauty salon<small>Website with bookings + salon admin panel: calendar, clients, statistics</small></div>'),
('<div>Bed & breakfast<small>Camere, colazione, richiesta disponibilità</small></div>','<div>Bed & breakfast<small>Rooms, breakfast, availability requests</small></div>'),
('<div>Impresa edile<small>Servizi, prima/dopo, richiesta preventivo</small></div>','<div>Construction company<small>Services, before/after, quote requests</small></div>'),
('<div>Palestra e personal training<small>Corsi, orari, abbonamenti + gestionale: iscritti, ingressi, prenotazioni corsi</small></div>','<div>Gym & personal training<small>Classes, timetable, memberships + admin panel: members, check-ins, class bookings</small></div>'),
('<div>Studio dentistico<small>Servizi, équipe, domande frequenti, richiesta visita</small></div>','<div>Dental clinic<small>Services, team, FAQ, appointment requests</small></div>'),
('<div>Officina e gommista<small>Servizi con prezzi, calcolo cambio gomme, prenotazione</small></div>','<div>Car repair & tyres<small>Services with prices, tyre-change calculator, booking</small></div>'),
('<div>Negozio di prodotti tipici<small>Catalogo con filtri, carrello, ordine su WhatsApp</small></div>','<div>Local food shop<small>Catalogue with filters, basket, order via WhatsApp</small></div>'),
('<div>Associazione e pro loco<small>Calendario eventi, iscrizione soci e volontari, 5×1000</small></div>','<div>Non-profit association<small>Events calendar, member and volunteer sign-up, tax donations</small></div>'),
('<h2>Come funziona</h2>','<h2>How it works</h2>'),
('<p class="lead">Semplice e senza sorprese.</p>','<p class="lead">Simple, with no surprises.</p>'),
('<h3>Ci sentiamo</h3><p>Mi racconti la tua attività e cosa ti serve. Ti propongo un\'idea e ti dico quanto costerebbe, senza impegno.</p>','<h3>We talk</h3><p>You tell me about your business and what you need. I suggest an idea and tell you what it would cost, with no obligation.</p>'),
('<h3>Ti mostro una bozza</h3><p>Vedi il sito prima di pagare il saldo e chiedi le modifiche.</p>','<h3>I show you a draft</h3><p>You see the website before paying the balance, and ask for any changes.</p>'),
('<h3>Va online</h3><p>Dominio, pubblicazione e scheda Google: me ne occupo io.</p>','<h3>It goes live</h3><p>Domain, publishing and your Google business profile: I handle it all.</p>'),
('<h2>Cosa è incluso</h2>','<h2>What\'s included</h2>'),
('<p class="lead">In ogni sito.</p>','<p class="lead">In every website.</p>'),
('<li>Design su misura, perfetto su smartphone</li>','<li>Custom design, perfect on smartphones</li>'),
('<li>Testi e struttura pensati per Google</li>','<li>Copy and structure designed for Google</li>'),
('<li>Pulsanti per chiamata, WhatsApp e mappa</li>','<li>Buttons for calls, WhatsApp and maps</li>'),
('<li>Privacy e cookie policy</li>','<li>Privacy and cookie policy</li>'),
('<li>Modulo contatti collegato alla tua email</li>','<li>Contact form linked to your email</li>'),
('<li>Assistenza e piccole modifiche dopo la consegna</li>','<li>Support and small changes after launch</li>'),
('<p class="kick">Chi sono</p>','<p class="kick">About me</p>'),
('<h2>Ciao, sono Luca.</h2>','<h2>Hi, I\'m Luca.</h2>'),
('<p>Creo siti web per attività locali: ristoranti, saloni, palestre, negozi, studi. Lavoro dalla <strong>provincia di Ravenna</strong>, ma posso seguirti ovunque tu sia.</p>','<p>I build websites for local businesses: restaurants, salons, gyms, shops, clinics. I work from the <strong>province of Ravenna, Italy</strong>, but I can work with you wherever you are.</p>'),
('<p>Mi piace costruire cose che funzionano davvero nella vita di tutti i giorni. Per questo, oltre ai siti, sviluppo anche piccoli gestionali su misura: prenotazioni, clienti, abbonamenti. Uso gli strumenti più moderni, compresa l\'intelligenza artificiale, per lavorare più velocemente e tenere i prezzi accessibili, ma ogni sito lo controllo e lo seguo io, dall\'inizio alla fine.</p>','<p>I like building things that genuinely work in everyday life. That\'s why, besides websites, I also develop small custom admin tools: bookings, clients, memberships. I use the latest tools, including artificial intelligence, to work faster and keep prices affordable, but I personally check and look after every website, from start to finish.</p>'),
('<p>Con me parli sempre con la stessa persona: niente call center, niente ticket. Mi scrivi e ti rispondo.</p>','<p>You always deal with the same person: no call centres, no tickets. You write to me and I reply.</p>'),
('<li><b>Una sola persona</b><span>di riferimento, dall\'idea alla messa online</span></li>','<li><b>One single contact</b><span>from the first idea to going live</span></li>'),
('<li><b>Risposta entro 24 ore</b><span>anche dopo la consegna</span></li>','<li><b>Reply within 24 hours</b><span>even after launch</span></li>'),
('<li><b>Pensati per il telefono</b><span>siti veloci, che si leggono bene ovunque</span></li>','<li><b>Built for phones</b><span>fast websites that read well everywhere</span></li>'),
('<h2>Parliamo del tuo sito</h2>','<h2>Let\'s talk about your website</h2>'),
('<p>Scrivimi due righe sulla tua attività: ti rispondo entro un giorno con qualche idea su come potrebbe essere il tuo sito. Senza impegno.</p>','<p>Drop me a couple of lines about your business: I\'ll reply within a day with some ideas for your website. No obligation.</p>'),
('<li><span>⏱️</span>Risposta entro 24 ore</li>','<li><span>⏱️</span>Reply within 24 hours</li>'),
('<li><span>💬</span>Prima chiacchierata gratuita</li>','<li><span>💬</span>First chat is free</li>'),
('value="Nuova richiesta dal sito lfbr.it"','value="Nuova richiesta dal sito lfbr.it (inglese)"'),
('value="https://lfbr.it/grazie.html"','value="https://lfbr.it/en/grazie.html"'),
('<label>Nome e cognome<input','<label>Full name<input'),
('<label><span>Telefono <small>(facoltativo)</small></span>','<label><span>Phone <small>(optional)</small></span>'),
('<label>Tipo di attività<select name="Attività"><option>Ristorante / bar</option><option>Parrucchiere / estetica</option><option>B&amp;B / struttura ricettiva</option><option>Impresa / artigiano</option><option>Negozio</option><option>Altro</option></select></label>','<label>Type of business<select name="Attività"><option>Restaurant / bar</option><option>Hair / beauty salon</option><option>B&amp;B / accommodation</option><option>Company / tradesperson</option><option>Shop</option><option>Other</option></select></label>'),
('<label class="full">Cosa ti serve?<select name="Richiesta"><option>Sito nuovo</option><option>Rifare il sito che ho</option><option>Sito + gestionale prenotazioni</option><option>Solo informazioni</option></select></label>','<label class="full">What do you need?<select name="Richiesta"><option>New website</option><option>Redo my current website</option><option>Website + booking admin panel</option><option>Just information</option></select></label>'),
('<label class="full">Messaggio<textarea name="Messaggio" rows="4" required placeholder="Es. ho una pizzeria a … e vorrei un sito con menù e prenotazioni"></textarea></label>','<label class="full">Message<textarea name="Messaggio" rows="4" required placeholder="E.g. I run a pizzeria in … and would like a website with a menu and bookings"></textarea></label>'),
('<span>Ho letto l\'<a href="privacy.html">informativa privacy</a> e acconsento a essere ricontattato.</span>','<span>I have read the <a href="privacy.html">privacy notice</a> and agree to be contacted.</span>'),
('<button class="btn full" type="submit">Invia richiesta</button>','<button class="btn full" type="submit">Send request</button>'),
('<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacy</a> · <a href="/area-clienti/">Area clienti</a> · Le attività nei siti di esempio sono di fantasia.</footer>','<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacy</a> · <a href="/area-clienti/">Client area</a> · The businesses in the example websites are fictional.</footer>'),
],'grazie':[
('<title>Richiesta inviata — LFBR</title>','<title>Request sent — LFBR</title>'),
('<h1>Grazie, richiesta inviata!</h1>','<h1>Thank you, request sent!</h1>'),
("<p>Ho ricevuto il tuo messaggio: ti rispondo entro 24 ore all'email che hai indicato. Nel frattempo puoi dare un'occhiata ai siti di esempio.</p>","<p>I've received your message and will reply within 24 hours to the email you gave. In the meantime, have a look at the example websites.</p>"),
('<a class="btn" href="/#esempi">Guarda gli esempi</a><a class="g" href="/">Torna alla home</a>','<a class="btn" href="/en/#esempi">See the examples</a><a class="g" href="/en/">Back to home</a>'),
],'privacy':[
('<title>Informativa privacy — LFBR</title>','<title>Privacy notice — LFBR</title>'),
('<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/">','<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/en/">'),
('<h1>Informativa privacy</h1>','<h1>Privacy notice</h1>'),
("<p class=\"upd\">Ai sensi dell'art. 13 del Regolamento UE 2016/679 (GDPR) · aggiornata a dicembre 2026</p>","<p class=\"upd\">Pursuant to Art. 13 of EU Regulation 2016/679 (GDPR) · updated December 2026. In case of doubt, the Italian version prevails.</p>"),
('<h2>Titolare del trattamento</h2>','<h2>Data controller</h2>'),
('<h2>Quali dati raccolgo</h2>','<h2>What data I collect</h2>'),
('<p>Solo i dati che inserisci nel modulo di contatto: nome, email, telefono (facoltativo), tipo di attività e il contenuto del messaggio.</p>','<p>Only the data you enter in the contact form: name, email, phone (optional), type of business and the content of your message.</p>'),
('<h2>Perché li uso</h2>','<h2>Why I use it</h2>'),
("<p>Esclusivamente per rispondere alla tua richiesta e, se lo chiedi, proporti un'idea per il tuo sito. La base giuridica è la tua richiesta e il consenso che dai inviando il modulo (art. 6.1.a e 6.1.b GDPR). Non uso i dati per newsletter o pubblicità e non li cedo a terzi.</p>","<p>Solely to reply to your request and, if you ask, to suggest an idea for your website. The legal basis is your request and the consent you give by submitting the form (Art. 6.1.a and 6.1.b GDPR). I do not use your data for newsletters or advertising and I do not pass it on to third parties.</p>"),
('<h2>Come vengono trattati</h2>','<h2>How it is processed</h2>'),
("<p>Il modulo viene inoltrato alla mia casella email tramite il servizio FormSubmit (formsubmit.co); la posta è gestita con Zoho Mail. Questi fornitori trattano i dati solo per consegnare e conservare i messaggi. Alcuni di essi possono trovarsi fuori dall'Unione Europea: in quel caso il trasferimento avviene con le garanzie previste dal GDPR.</p>","<p>The form is forwarded to my mailbox via the FormSubmit service (formsubmit.co); email is handled with Zoho Mail. These providers process the data only to deliver and store messages. Some of them may be located outside the European Union: in that case the transfer takes place with the safeguards required by the GDPR.</p>"),
('<h2>Per quanto tempo</h2>','<h2>How long I keep it</h2>'),
('<p>Conservo i messaggi per il tempo necessario a gestire la richiesta e, se poi lavoriamo insieme, per gli eventuali obblighi di legge collegati. In assenza di seguito, al massimo 24 mesi.</p>','<p>I keep messages for as long as needed to handle your request and, if we then work together, for any related legal obligations. If nothing follows, for a maximum of 24 months.</p>'),
('<h2>I tuoi diritti</h2>','<h2>Your rights</h2>'),
('<p>Puoi chiedere in qualsiasi momento di accedere ai tuoi dati, correggerli, cancellarli, limitarne il trattamento, opporti o revocare il consenso, scrivendo a <a href="mailto:info@lfbr.it">info@lfbr.it</a>. Hai anche il diritto di proporre reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>','<p>At any time you can ask to access, correct or delete your data, restrict its processing, object, or withdraw your consent, by writing to <a href="mailto:info@lfbr.it">info@lfbr.it</a>. You also have the right to lodge a complaint with the Italian Data Protection Authority (garanteprivacy.it).</p>'),
('<h2>Cookie</h2>','<h2>Cookies</h2>'),
("<p>Questo sito non usa cookie di profilazione né strumenti di statistica. Non vengono caricate risorse da servizi esterni: anche i caratteri tipografici sono ospitati direttamente su lfbr.it.</p>","<p>This website does not use profiling cookies or analytics tools. No resources are loaded from external services: even the fonts are hosted directly on lfbr.it. The language you choose is remembered in your browser's local storage, with no tracking cookies.</p>"),
]}
T['es']={'index':[
('<title>LFBR — Siti web per attività locali · Provincia di Ravenna</title>','<title>LFBR — Sitios web para negocios locales · Rávena, Italia</title>'),
('content="Siti web veloci e curati per ristoranti, saloni, palestre, negozi e attività locali in provincia di Ravenna. Pronti in pochi giorni, con assistenza inclusa."','content="Sitios web rápidos y cuidados para restaurantes, peluquerías, gimnasios, tiendas y negocios locales. Listos en pocos días, con asistencia incluida. Desde Rávena, Italia."'),
('<a class="logo" href="/">','<a class="logo" href="/es/">'),
('<a class="nl" href="#esempi">Esempi</a><a class="nl" href="#chi-sono">Chi sono</a>','<a class="nl" href="#esempi">Ejemplos</a><a class="nl" href="#chi-sono">Sobre mí</a>'),
('<a class="c" href="#contatti">Contattami</a>','<a class="c" href="#contatti">Contáctame</a>'),
('<b>●</b> Disponibile per nuovi progetti','<b>●</b> Disponible para nuevos proyectos'),
('<h1>Siti web per <span>attività locali</span>, pronti in pochi giorni.</h1>','<h1>Sitios web para <span>negocios locales</span>, listos en pocos días.</h1>'),
('<p>Ristoranti, saloni, B&B e imprese: un sito veloce, bello su smartphone e facile da trovare su Google. Ci penso io dalla A alla Z, anche dopo la consegna.</p>','<p>Restaurantes, peluquerías, B&B y empresas: un sitio rápido, bonito en el móvil y fácil de encontrar en Google. Me encargo de todo, de la A a la Z, también después de la entrega.</p>'),
('<a class="btn" href="#esempi">Guarda gli esempi</a><a class="btn g" href="#contatti">Parliamone</a>','<a class="btn" href="#esempi">Ver los ejemplos</a><a class="btn g" href="#contatti">Hablemos</a>'),
('<h2>Siti di esempio</h2>','<h2>Sitios de ejemplo</h2>'),
('Nove progetti dimostrativi, con attività inventate, per farti vedere cosa posso realizzare per la tua. Aprili anche dal telefono.','Nueve proyectos de demostración, con negocios inventados, para que veas lo que puedo crear para el tuyo. Ábrelos también desde el móvil. Los sitios de ejemplo están en italiano.'),
('<span class="tag">Include gestionale</span>','<span class="tag">Incluye panel de gestión</span>','all'),('>Vedi il sito →</a>','>Ver el sitio →</a>','all'),('>Apri il gestionale →</a>','>Abrir el panel →</a>','all'),
('<div>Pizzeria<small>Menù a schede, orari, prenotazione WhatsApp</small></div>','<div>Pizzería<small>Carta por pestañas, horarios, reservas por WhatsApp</small></div>'),
('<div>Parrucchiere ed estetica<small>Sito con prenotazioni + gestionale per il salone: agenda, clienti, statistiche</small></div>','<div>Peluquería y estética<small>Sitio con reservas + panel de gestión del salón: agenda, clientes, estadísticas</small></div>'),
('<div>Bed & breakfast<small>Camere, colazione, richiesta disponibilità</small></div>','<div>Bed & breakfast<small>Habitaciones, desayuno, consulta de disponibilidad</small></div>'),
('<div>Impresa edile<small>Servizi, prima/dopo, richiesta preventivo</small></div>','<div>Empresa de construcción<small>Servicios, antes/después, solicitud de presupuesto</small></div>'),
('<div>Palestra e personal training<small>Corsi, orari, abbonamenti + gestionale: iscritti, ingressi, prenotazioni corsi</small></div>','<div>Gimnasio y entrenamiento personal<small>Clases, horarios, cuotas + panel de gestión: socios, entradas, reservas de clases</small></div>'),
('<div>Studio dentistico<small>Servizi, équipe, domande frequenti, richiesta visita</small></div>','<div>Clínica dental<small>Servicios, equipo, preguntas frecuentes, solicitud de cita</small></div>'),
('<div>Officina e gommista<small>Servizi con prezzi, calcolo cambio gomme, prenotazione</small></div>','<div>Taller y neumáticos<small>Servicios con precios, calculadora de cambio de neumáticos, reservas</small></div>'),
('<div>Negozio di prodotti tipici<small>Catalogo con filtri, carrello, ordine su WhatsApp</small></div>','<div>Tienda de productos típicos<small>Catálogo con filtros, cesta, pedido por WhatsApp</small></div>'),
('<div>Associazione e pro loco<small>Calendario eventi, iscrizione soci e volontari, 5×1000</small></div>','<div>Asociación sin ánimo de lucro<small>Calendario de eventos, alta de socios y voluntarios, donaciones</small></div>'),
('<h2>Come funziona</h2>','<h2>Cómo funciona</h2>'),
('<p class="lead">Semplice e senza sorprese.</p>','<p class="lead">Sencillo y sin sorpresas.</p>'),
('<h3>Ci sentiamo</h3><p>Mi racconti la tua attività e cosa ti serve. Ti propongo un\'idea e ti dico quanto costerebbe, senza impegno.</p>','<h3>Hablamos</h3><p>Me cuentas tu negocio y lo que necesitas. Te propongo una idea y te digo cuánto costaría, sin compromiso.</p>'),
('<h3>Ti mostro una bozza</h3><p>Vedi il sito prima di pagare il saldo e chiedi le modifiche.</p>','<h3>Te enseño un borrador</h3><p>Ves el sitio antes de pagar el resto y pides los cambios.</p>'),
('<h3>Va online</h3><p>Dominio, pubblicazione e scheda Google: me ne occupo io.</p>','<h3>Se publica</h3><p>Dominio, publicación y ficha de Google: me encargo yo.</p>'),
('<h2>Cosa è incluso</h2>','<h2>Qué incluye</h2>'),
('<p class="lead">In ogni sito.</p>','<p class="lead">En cada sitio.</p>'),
('<li>Design su misura, perfetto su smartphone</li>','<li>Diseño a medida, perfecto en el móvil</li>'),
('<li>Testi e struttura pensati per Google</li>','<li>Textos y estructura pensados para Google</li>'),
('<li>Pulsanti per chiamata, WhatsApp e mappa</li>','<li>Botones para llamar, WhatsApp y mapa</li>'),
('<li>Privacy e cookie policy</li>','<li>Política de privacidad y de cookies</li>'),
('<li>Modulo contatti collegato alla tua email</li>','<li>Formulario de contacto conectado a tu email</li>'),
('<li>Assistenza e piccole modifiche dopo la consegna</li>','<li>Asistencia y pequeños cambios después de la entrega</li>'),
('<p class="kick">Chi sono</p>','<p class="kick">Sobre mí</p>'),
('<h2>Ciao, sono Luca.</h2>','<h2>Hola, soy Luca.</h2>'),
('<p>Creo siti web per attività locali: ristoranti, saloni, palestre, negozi, studi. Lavoro dalla <strong>provincia di Ravenna</strong>, ma posso seguirti ovunque tu sia.</p>','<p>Creo sitios web para negocios locales: restaurantes, peluquerías, gimnasios, tiendas, clínicas. Trabajo desde la <strong>provincia de Rávena, en Italia</strong>, pero puedo ayudarte estés donde estés.</p>'),
('<p>Mi piace costruire cose che funzionano davvero nella vita di tutti i giorni. Per questo, oltre ai siti, sviluppo anche piccoli gestionali su misura: prenotazioni, clienti, abbonamenti. Uso gli strumenti più moderni, compresa l\'intelligenza artificiale, per lavorare più velocemente e tenere i prezzi accessibili, ma ogni sito lo controllo e lo seguo io, dall\'inizio alla fine.</p>','<p>Me gusta construir cosas que funcionen de verdad en el día a día. Por eso, además de sitios web, desarrollo pequeños paneles de gestión a medida: reservas, clientes, cuotas. Uso las herramientas más modernas, incluida la inteligencia artificial, para trabajar más rápido y mantener precios asequibles, pero cada sitio lo reviso y lo sigo yo, de principio a fin.</p>'),
('<p>Con me parli sempre con la stessa persona: niente call center, niente ticket. Mi scrivi e ti rispondo.</p>','<p>Conmigo hablas siempre con la misma persona: sin centralitas ni tickets. Me escribes y te respondo.</p>'),
('<li><b>Una sola persona</b><span>di riferimento, dall\'idea alla messa online</span></li>','<li><b>Una sola persona</b><span>de contacto, de la idea a la publicación</span></li>'),
('<li><b>Risposta entro 24 ore</b><span>anche dopo la consegna</span></li>','<li><b>Respuesta en 24 horas</b><span>también después de la entrega</span></li>'),
('<li><b>Pensati per il telefono</b><span>siti veloci, che si leggono bene ovunque</span></li>','<li><b>Pensados para el móvil</b><span>sitios rápidos que se leen bien en cualquier parte</span></li>'),
('<h2>Parliamo del tuo sito</h2>','<h2>Hablemos de tu sitio web</h2>'),
('<p>Scrivimi due righe sulla tua attività: ti rispondo entro un giorno con qualche idea su come potrebbe essere il tuo sito. Senza impegno.</p>','<p>Escríbeme un par de líneas sobre tu negocio: te respondo en un día con algunas ideas para tu sitio. Sin compromiso.</p>'),
('<li><span>⏱️</span>Risposta entro 24 ore</li>','<li><span>⏱️</span>Respuesta en 24 horas</li>'),
('<li><span>💬</span>Prima chiacchierata gratuita</li>','<li><span>💬</span>Primera charla gratuita</li>'),
('value="Nuova richiesta dal sito lfbr.it"','value="Nuova richiesta dal sito lfbr.it (spagnolo)"'),
('value="https://lfbr.it/grazie.html"','value="https://lfbr.it/es/grazie.html"'),
('<label>Nome e cognome<input','<label>Nombre y apellidos<input'),
('<label><span>Telefono <small>(facoltativo)</small></span>','<label><span>Teléfono <small>(opcional)</small></span>'),
('<label>Tipo di attività<select name="Attività"><option>Ristorante / bar</option><option>Parrucchiere / estetica</option><option>B&amp;B / struttura ricettiva</option><option>Impresa / artigiano</option><option>Negozio</option><option>Altro</option></select></label>','<label>Tipo de negocio<select name="Attività"><option>Restaurante / bar</option><option>Peluquería / estética</option><option>B&amp;B / alojamiento</option><option>Empresa / profesional</option><option>Tienda</option><option>Otro</option></select></label>'),
('<label class="full">Cosa ti serve?<select name="Richiesta"><option>Sito nuovo</option><option>Rifare il sito che ho</option><option>Sito + gestionale prenotazioni</option><option>Solo informazioni</option></select></label>','<label class="full">¿Qué necesitas?<select name="Richiesta"><option>Sitio nuevo</option><option>Rehacer mi sitio actual</option><option>Sitio + panel de reservas</option><option>Solo información</option></select></label>'),
('<label class="full">Messaggio<textarea name="Messaggio" rows="4" required placeholder="Es. ho una pizzeria a … e vorrei un sito con menù e prenotazioni"></textarea></label>','<label class="full">Mensaje<textarea name="Messaggio" rows="4" required placeholder="Ej. tengo una pizzería en … y quiero un sitio con carta y reservas"></textarea></label>'),
('<span>Ho letto l\'<a href="privacy.html">informativa privacy</a> e acconsento a essere ricontattato.</span>','<span>He leído la <a href="privacy.html">política de privacidad</a> y acepto ser contactado.</span>'),
('<button class="btn full" type="submit">Invia richiesta</button>','<button class="btn full" type="submit">Enviar solicitud</button>'),
('<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacy</a> · <a href="/area-clienti/">Area clienti</a> · Le attività nei siti di esempio sono di fantasia.</footer>','<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacidad</a> · <a href="/area-clienti/">Área de clientes</a> · Los negocios de los sitios de ejemplo son ficticios.</footer>'),
],'grazie':[
('<title>Richiesta inviata — LFBR</title>','<title>Solicitud enviada — LFBR</title>'),
('<h1>Grazie, richiesta inviata!</h1>','<h1>¡Gracias, solicitud enviada!</h1>'),
("<p>Ho ricevuto il tuo messaggio: ti rispondo entro 24 ore all'email che hai indicato. Nel frattempo puoi dare un'occhiata ai siti di esempio.</p>","<p>He recibido tu mensaje: te respondo en 24 horas al email que has indicado. Mientras tanto, echa un vistazo a los sitios de ejemplo.</p>"),
('<a class="btn" href="/#esempi">Guarda gli esempi</a><a class="g" href="/">Torna alla home</a>','<a class="btn" href="/es/#esempi">Ver los ejemplos</a><a class="g" href="/es/">Volver al inicio</a>'),
],'privacy':[
('<title>Informativa privacy — LFBR</title>','<title>Política de privacidad — LFBR</title>'),
('<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/">','<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/es/">'),
('<h1>Informativa privacy</h1>','<h1>Política de privacidad</h1>'),
("<p class=\"upd\">Ai sensi dell'art. 13 del Regolamento UE 2016/679 (GDPR) · aggiornata a dicembre 2026</p>","<p class=\"upd\">Conforme al art. 13 del Reglamento UE 2016/679 (RGPD) · actualizada en diciembre de 2026. En caso de duda, prevalece la versión italiana.</p>"),
('<h2>Titolare del trattamento</h2>','<h2>Responsable del tratamiento</h2>'),
('<h2>Quali dati raccolgo</h2>','<h2>Qué datos recojo</h2>'),
('<p>Solo i dati che inserisci nel modulo di contatto: nome, email, telefono (facoltativo), tipo di attività e il contenuto del messaggio.</p>','<p>Solo los datos que introduces en el formulario de contacto: nombre, email, teléfono (opcional), tipo de negocio y el contenido del mensaje.</p>'),
('<h2>Perché li uso</h2>','<h2>Para qué los uso</h2>'),
("<p>Esclusivamente per rispondere alla tua richiesta e, se lo chiedi, proporti un'idea per il tuo sito. La base giuridica è la tua richiesta e il consenso che dai inviando il modulo (art. 6.1.a e 6.1.b GDPR). Non uso i dati per newsletter o pubblicità e non li cedo a terzi.</p>","<p>Únicamente para responder a tu solicitud y, si lo pides, proponerte una idea para tu sitio. La base jurídica es tu solicitud y el consentimiento que das al enviar el formulario (art. 6.1.a y 6.1.b RGPD). No uso los datos para newsletters ni publicidad y no los cedo a terceros.</p>"),
('<h2>Come vengono trattati</h2>','<h2>Cómo se tratan</h2>'),
("<p>Il modulo viene inoltrato alla mia casella email tramite il servizio FormSubmit (formsubmit.co); la posta è gestita con Zoho Mail. Questi fornitori trattano i dati solo per consegnare e conservare i messaggi. Alcuni di essi possono trovarsi fuori dall'Unione Europea: in quel caso il trasferimento avviene con le garanzie previste dal GDPR.</p>","<p>El formulario se reenvía a mi buzón a través del servicio FormSubmit (formsubmit.co); el correo se gestiona con Zoho Mail. Estos proveedores tratan los datos solo para entregar y conservar los mensajes. Algunos pueden estar fuera de la Unión Europea: en ese caso la transferencia se realiza con las garantías previstas por el RGPD.</p>"),
('<h2>Per quanto tempo</h2>','<h2>Durante cuánto tiempo</h2>'),
('<p>Conservo i messaggi per il tempo necessario a gestire la richiesta e, se poi lavoriamo insieme, per gli eventuali obblighi di legge collegati. In assenza di seguito, al massimo 24 mesi.</p>','<p>Conservo los mensajes el tiempo necesario para gestionar la solicitud y, si después trabajamos juntos, para las posibles obligaciones legales relacionadas. Si no hay continuidad, como máximo 24 meses.</p>'),
('<h2>I tuoi diritti</h2>','<h2>Tus derechos</h2>'),
('<p>Puoi chiedere in qualsiasi momento di accedere ai tuoi dati, correggerli, cancellarli, limitarne il trattamento, opporti o revocare il consenso, scrivendo a <a href="mailto:info@lfbr.it">info@lfbr.it</a>. Hai anche il diritto di proporre reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>','<p>Puedes pedir en cualquier momento acceder a tus datos, rectificarlos, suprimirlos, limitar su tratamiento, oponerte o retirar el consentimiento, escribiendo a <a href="mailto:info@lfbr.it">info@lfbr.it</a>. También tienes derecho a presentar una reclamación ante la autoridad italiana de protección de datos (garanteprivacy.it).</p>'),
('<h2>Cookie</h2>','<h2>Cookies</h2>'),
("<p>Questo sito non usa cookie di profilazione né strumenti di statistica. Non vengono caricate risorse da servizi esterni: anche i caratteri tipografici sono ospitati direttamente su lfbr.it.</p>","<p>Este sitio no usa cookies de perfilado ni herramientas de estadística. No se cargan recursos de servicios externos: incluso las fuentes tipográficas se alojan directamente en lfbr.it. El idioma que eliges se recuerda en el almacenamiento local de tu navegador, sin cookies de seguimiento.</p>"),
]}
# extra line in Italian privacy about language storage (idempotent)
it_priv=rd('privacy.html')
old="ospitati direttamente su lfbr.it.</p>"
if "La lingua che scegli" not in it_priv:
    it_priv=rep(it_priv,old,"ospitati direttamente su lfbr.it. La lingua che scegli viene ricordata nella memoria locale del tuo browser, senza cookie di tracciamento.</p>");wr('privacy.html',it_priv)
it_priv_for_tr=it_priv.replace(" La lingua che scegli viene ricordata nella memoria locale del tuo browser, senza cookie di tracciamento.","")
for lang in ['en','es']:
    s=localize(rd('index.html'),lang,'',T[lang]['index']);s=demo_links(s);wr(f'{lang}/index.html',s)
    s=localize(rd('grazie.html'),lang,'grazie.html',T[lang]['grazie']);wr(f'{lang}/grazie.html',s)
    s=localize(it_priv_for_tr,lang,'privacy.html',T[lang]['privacy']);wr(f'{lang}/privacy.html',s)
print("built")
