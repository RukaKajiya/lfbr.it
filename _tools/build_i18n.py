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
# grazie rimossa
#it_grazie=inject_it('grazie.html','<div class="box">','<div class="box">§'.replace('§','<div style="display:flex;justify-content:center;margin-bottom:1.5rem">§</div>'))
it_priv=inject_it('privacy.html','<nav><a href="/">LFBR<span>.</span></a></nav>','<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/">LFBR<span>.</span></a>§</nav>')

def localize(s,lang,page,pairs):
    s=s.replace(switcher('it',page),switcher(lang,page))
    s=s.replace(REDIR,'')
    s=rep(s,'<html lang="it">',f'<html lang="{lang}">')
    for pr in pairs:
        s=rep(s,pr[0],pr[1],0 if len(pr)>2 else 1)
    return s

DEMOS=['pizzeria/','parrucchiere/gestione/','parrucchiere/','bnb/','edilizia/','palestra/gestione/','palestra/','dentista/','officina/','negozio/','associazione/','ciclismo/']
def demo_links(s):
    for d in DEMOS:s=s.replace(f'href="{d}"',f'href="../{d}"')
    return s

# ---------- 2. translations ----------
T={}
T['en']={'index':[
('<h2 id="caffe-t">Offrimi un caffè</h2>','<h2 id="caffe-t">Buy me a coffee</h2>'),
("<p>Il sito è senza pubblicità. Se i progetti ti sono piaciuti, con un caffè mi aiuti a coprire dominio e posta.</p>","<p>This site has no ads. If you liked the projects, a coffee helps me cover the domain and email.</p>"),
('caffè offerti finora. Grazie a:','coffees so far. Thanks to:'),
('>Offri un caffè con PayPal</a>','>Buy me a coffee with PayPal</a>'),
('<title>LFBR — Progetti web di Luca Fabbri</title>','<title>LFBR — Web projects by Luca Fabbri</title>'),
('content="Portfolio personale di Luca Fabbri: progetti dimostrativi di siti web e piccoli gestionali, con attività e dati inventati."','content="Personal portfolio of Luca Fabbri: demo website and small admin-tool projects, with made-up businesses and data."'),
('<a class="logo" href="/">','<a class="logo" href="/en/">'),
('<a class="nl" href="#esempi">Progetti</a><a class="nl" href="#chi-sono">Chi sono</a>','<a class="nl" href="#esempi">Projects</a><a class="nl" href="#chi-sono">About me</a>'),
('<b>●</b> Portfolio personale','<b>●</b> Personal portfolio'),
('<h1>Siti per associazioni sportive, <span>fatti per passione</span>.</h1>','<h1>Websites for sports clubs, <span>built for fun</span>.</h1>'),
("<p>Qui raccolgo i miei progetti web. In questo periodo mi dedico ai siti per le associazioni sportive: calendario degli appuntamenti, iscrizioni, volontari e sponsor, tutto comodo dal telefono. Li costruisco per sperimentare con il design, il web e l'intelligenza artificiale.</p>","<p>This is where I collect my web projects. Right now I am focusing on websites for amateur sports clubs: events calendar, sign-ups, volunteers and sponsors, all easy to use on a phone. I build them to experiment with design, the web and artificial intelligence.</p>"),
('<a class="btn" href="#esempi">Guarda i progetti</a>','<a class="btn" href="#esempi">See the projects</a>'),
('<h2>Progetti</h2>','<h2>Projects</h2>'),
('Progetti dimostrativi per associazioni sportive: società, persone e dati sono inventati. Aprili anche dal telefono.','Demo projects for sports clubs: clubs, people and data are all made up. Try them on your phone too. The demo sites are in Italian.'),
('<div>Associazione ciclistica<small>Uscite di gruppo, percorsi con altimetria e GPX, granfondo</small></div>','<div>Cycling club<small>Group rides, routes with elevation profile and GPX, sportive event</small></div>'),
('<!-- Progetti nascosti per ora (le pagine restano online):','<!-- Hidden projects:'),
('<span class="tag">Include gestionale</span>','<span class="tag">Includes admin panel</span>','all'),('>Vedi il sito →</a>','>See the website →</a>','all'),('>Apri il gestionale →</a>','>Open the admin panel →</a>','all'),
('<div>Pizzeria<small>Menù a schede, orari, prenotazione WhatsApp</small></div>','<div>Pizzeria<small>Tabbed menu, opening hours, WhatsApp booking</small></div>'),
('<div>Parrucchiere ed estetica<small>Sito con prenotazioni + gestionale per il salone: agenda, clienti, statistiche</small></div>','<div>Hair & beauty salon<small>Website with bookings + salon admin panel: calendar, clients, statistics</small></div>'),
('<div>Bed & breakfast<small>Camere, colazione, richiesta disponibilità</small></div>','<div>Bed & breakfast<small>Rooms, breakfast, availability requests</small></div>'),
('<div>Impresa edile<small>Servizi, prima/dopo, richiesta preventivo</small></div>','<div>Construction company<small>Services, before/after, quote requests</small></div>'),
('<div>Palestra e personal training<small>Corsi, orari, abbonamenti + gestionale: iscritti, ingressi, prenotazioni corsi</small></div>','<div>Gym & personal training<small>Classes, timetable, memberships + admin panel: members, check-ins, class bookings</small></div>'),
('<div>Studio dentistico<small>Servizi, équipe, domande frequenti, richiesta visita</small></div>','<div>Dental clinic<small>Services, team, FAQ, appointment requests</small></div>'),
('<div>Officina e gommista<small>Servizi con prezzi, calcolo cambio gomme, prenotazione</small></div>','<div>Car repair & tyres<small>Services with prices, tyre-change calculator, booking</small></div>'),
('<div>Negozio di prodotti tipici<small>Catalogo con filtri, carrello, ordine su WhatsApp</small></div>','<div>Local food shop<small>Catalogue with filters, basket, order via WhatsApp</small></div>'),
('<div>Associazione sportiva<small>Calendario partite, iscrizioni, volontari e sponsor</small></div>','<div>Amateur sports club<small>Match calendar, sign-ups, volunteers and sponsors</small></div>'),
('<p class="kick">Chi sono</p>','<p class="kick">About me</p>'),
('<h2>Ciao, sono Luca.</h2>','<h2>Hi, I\'m Luca.</h2>'),
('<p>Vivo in <strong>provincia di Ravenna</strong> e nel tempo libero costruisco siti web e piccoli gestionali.</p>','<p>I live in the <strong>province of Ravenna, Italy</strong>, and in my free time I build websites and small admin tools.</p>'),
("<p>Mi piace capire come uno strumento può diventare davvero utile nella vita di tutti i giorni: un'agenda di appuntamenti, un archivio clienti, un calendario di eventi. Per sviluppare uso strumenti moderni, compresa l'intelligenza artificiale, e ogni progetto lo curo io dall'inizio alla fine.</p>","<p>I like figuring out how a tool can become genuinely useful in everyday life: an appointment calendar, a client list, an events calendar. I use modern tools, including artificial intelligence, and I look after every project myself from start to finish.</p>"),
('<p>Per curiosità o due chiacchiere sui progetti puoi scrivermi a <a href="mailto:info@lfbr.it">info@lfbr.it</a>.</p>','<p>If you are curious or want to chat about the projects, write to me at <a href="mailto:info@lfbr.it">info@lfbr.it</a>.</p>'),
("<li><b>Dati di fantasia</b><span>attività, persone e numeri sono inventati</span></li>","<li><b>Made-up data</b><span>businesses, people and numbers are invented</span></li>"),
('<li><b>Leggeri e veloci</b><span>caratteri ospitati sul sito, niente servizi esterni</span></li>','<li><b>Light and fast</b><span>self-hosted fonts, no external services</span></li>'),
('<li><b>Pensati per il telefono</b><span>siti veloci, che si leggono bene ovunque</span></li>','<li><b>Built for phones</b><span>fast websites that read well everywhere</span></li>'),
('<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacy</a> · Le attività nei progetti sono di fantasia.</footer>','<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacy</a> · The businesses in the projects are fictional.</footer>'),
],'privacy':[
('<title>Informativa privacy — LFBR</title>','<title>Privacy notice — LFBR</title>'),
('<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/">','<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/en/">'),
('<h1>Informativa privacy</h1>','<h1>Privacy notice</h1>'),
("<p class=\"upd\">Ai sensi dell'art. 13 del Regolamento UE 2016/679 (GDPR) · aggiornata a dicembre 2026</p>","<p class=\"upd\">Pursuant to Art. 13 of EU Regulation 2016/679 (GDPR) · updated December 2026. In case of doubt, the Italian version prevails.</p>"),
('<h2>Titolare del trattamento</h2>','<h2>Data controller</h2>'),
('<h2>Quali dati raccolgo</h2>','<h2>What data I collect</h2>'),
('<h2>Perché li uso</h2>','<h2>Why I use it</h2>'),
('<h2>Come vengono trattati</h2>','<h2>How it is processed</h2>'),
('<h2>Per quanto tempo</h2>','<h2>How long I keep it</h2>'),
('<h2>I tuoi diritti</h2>','<h2>Your rights</h2>'),
('<p>Puoi chiedere in qualsiasi momento di accedere ai tuoi dati, correggerli, cancellarli, limitarne il trattamento, opporti o revocare il consenso, scrivendo a <a href="mailto:info@lfbr.it">info@lfbr.it</a>. Hai anche il diritto di proporre reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>','<p>At any time you can ask to access, correct or delete your data, restrict its processing, object, or withdraw your consent, by writing to <a href="mailto:info@lfbr.it">info@lfbr.it</a>. You also have the right to lodge a complaint with the Italian Data Protection Authority (garanteprivacy.it).</p>'),
('<h2>Cookie</h2>','<h2>Cookies</h2>'),
("<p>Questo sito non usa cookie di profilazione né strumenti di statistica. Non vengono caricate risorse da servizi esterni: anche i caratteri tipografici sono ospitati direttamente su lfbr.it.</p>","<p>This website does not use profiling cookies or analytics tools. No resources are loaded from external services: even the fonts are hosted directly on lfbr.it. The language you choose is remembered in your browser's local storage, with no tracking cookies.</p>"),
('<p>Tratto i dati che mi mandi se mi scrivi via email (il tuo indirizzo, il nome se lo indichi e il contenuto del messaggio) e quelli che inserisci nel questionario per la richiesta di un sito, che invio solo a chi me lo chiede: nome, contatti e informazioni sulla tua attività.</p>', '<p>I process the data you send me if you write to me by email (your address, your name if you give it and the content of the message) and the data you enter in the website request questionnaire, which I only send to people who ask for it: name, contact details and information about your business.</p>'),
('<p>Esclusivamente per risponderti. La base giuridica è la tua richiesta di essere ricontattato (art. 6.1.b GDPR). Non uso i dati per newsletter o pubblicità e non li cedo a terzi.</p>','<p>Solely to reply to you. The legal basis is your request to be contacted (Art. 6.1.b GDPR). I do not use your data for newsletters or advertising and I do not pass it on to third parties.</p>'),
("<p>La posta è gestita con Zoho Mail, che tratta i dati solo per consegnare e conservare i messaggi. Le risposte al questionario mi arrivano via email tramite il servizio FormSubmit. Questi fornitori possono trovarsi anche fuori dall'Unione Europea: in quel caso il trasferimento avviene con le garanzie previste dal GDPR.</p>", '<p>Email is handled with Zoho Mail, which processes data only to deliver and store messages. Questionnaire answers reach me by email through the FormSubmit service. These providers may be located outside the European Union: in that case the transfer takes place with the safeguards required by the GDPR.</p>'),
('<p>Conservo i messaggi per il tempo necessario a risponderti, e comunque al massimo 24 mesi.</p>','<p>I keep messages for as long as needed to reply to you, and for a maximum of 24 months.</p>'),

]}
T['es']={'index':[
('<h2 id="caffe-t">Offrimi un caffè</h2>','<h2 id="caffe-t">Invítame a un café</h2>'),
("<p>Il sito è senza pubblicità. Se i progetti ti sono piaciuti, con un caffè mi aiuti a coprire dominio e posta.</p>","<p>Este sitio no tiene publicidad. Si te han gustado los proyectos, con un café me ayudas a pagar el dominio y el correo.</p>"),
('caffè offerti finora. Grazie a:','cafés hasta ahora. Gracias a:'),
('>Offri un caffè con PayPal</a>','>Invítame a un café con PayPal</a>'),
('<title>LFBR — Progetti web di Luca Fabbri</title>','<title>LFBR — Proyectos web de Luca Fabbri</title>'),
('content="Portfolio personale di Luca Fabbri: progetti dimostrativi di siti web e piccoli gestionali, con attività e dati inventati."','content="Portfolio personal de Luca Fabbri: proyectos de demostración de sitios web y pequeños paneles de gestión, con negocios y datos inventados."'),
('<a class="logo" href="/">','<a class="logo" href="/es/">'),
('<a class="nl" href="#esempi">Progetti</a><a class="nl" href="#chi-sono">Chi sono</a>','<a class="nl" href="#esempi">Proyectos</a><a class="nl" href="#chi-sono">Sobre mí</a>'),
('<b>●</b> Portfolio personale','<b>●</b> Portfolio personal'),
('<h1>Siti per associazioni sportive, <span>fatti per passione</span>.</h1>','<h1>Sitios web para clubes deportivos, <span>hechos por pasión</span>.</h1>'),
("<p>Qui raccolgo i miei progetti web. In questo periodo mi dedico ai siti per le associazioni sportive: calendario degli appuntamenti, iscrizioni, volontari e sponsor, tutto comodo dal telefono. Li costruisco per sperimentare con il design, il web e l'intelligenza artificiale.</p>","<p>Aquí reúno mis proyectos web. En este momento me dedico a sitios para clubes deportivos aficionados: calendario de citas, inscripciones, voluntarios y patrocinadores, todo cómodo desde el móvil. Los construyo para experimentar con el diseño, la web y la inteligencia artificial.</p>"),
('<a class="btn" href="#esempi">Guarda i progetti</a>','<a class="btn" href="#esempi">Ver los proyectos</a>'),
('<h2>Progetti</h2>','<h2>Proyectos</h2>'),
('Progetti dimostrativi per associazioni sportive: società, persone e dati sono inventati. Aprili anche dal telefono.','Proyectos de demostración para clubes deportivos: clubes, personas y datos son inventados. Ábrelos también desde el móvil. Los sitios de ejemplo están en italiano.'),
('<div>Associazione ciclistica<small>Uscite di gruppo, percorsi con altimetria e GPX, granfondo</small></div>','<div>Club ciclista<small>Salidas en grupo, rutas con perfil de altitud y GPX, marcha cicloturista</small></div>'),
('<!-- Progetti nascosti per ora (le pagine restano online):','<!-- Proyectos ocultos:'),
('<span class="tag">Include gestionale</span>','<span class="tag">Incluye panel de gestión</span>','all'),('>Vedi il sito →</a>','>Ver el sitio →</a>','all'),('>Apri il gestionale →</a>','>Abrir el panel →</a>','all'),
('<div>Pizzeria<small>Menù a schede, orari, prenotazione WhatsApp</small></div>','<div>Pizzería<small>Carta por pestañas, horarios, reservas por WhatsApp</small></div>'),
('<div>Parrucchiere ed estetica<small>Sito con prenotazioni + gestionale per il salone: agenda, clienti, statistiche</small></div>','<div>Peluquería y estética<small>Sitio con reservas + panel de gestión del salón: agenda, clientes, estadísticas</small></div>'),
('<div>Bed & breakfast<small>Camere, colazione, richiesta disponibilità</small></div>','<div>Bed & breakfast<small>Habitaciones, desayuno, consulta de disponibilidad</small></div>'),
('<div>Impresa edile<small>Servizi, prima/dopo, richiesta preventivo</small></div>','<div>Empresa de construcción<small>Servicios, antes/después, solicitud de presupuesto</small></div>'),
('<div>Palestra e personal training<small>Corsi, orari, abbonamenti + gestionale: iscritti, ingressi, prenotazioni corsi</small></div>','<div>Gimnasio y entrenamiento personal<small>Clases, horarios, cuotas + panel de gestión: socios, entradas, reservas de clases</small></div>'),
('<div>Studio dentistico<small>Servizi, équipe, domande frequenti, richiesta visita</small></div>','<div>Clínica dental<small>Servicios, equipo, preguntas frecuentes, solicitud de cita</small></div>'),
('<div>Officina e gommista<small>Servizi con prezzi, calcolo cambio gomme, prenotazione</small></div>','<div>Taller y neumáticos<small>Servicios con precios, calculadora de cambio de neumáticos, reservas</small></div>'),
('<div>Negozio di prodotti tipici<small>Catalogo con filtri, carrello, ordine su WhatsApp</small></div>','<div>Tienda de productos típicos<small>Catálogo con filtros, cesta, pedido por WhatsApp</small></div>'),
('<div>Associazione sportiva<small>Calendario partite, iscrizioni, volontari e sponsor</small></div>','<div>Club deportivo aficionado<small>Calendario de partidos, inscripciones, voluntarios y patrocinadores</small></div>'),
('<p class="kick">Chi sono</p>','<p class="kick">Sobre mí</p>'),
('<h2>Ciao, sono Luca.</h2>','<h2>Hola, soy Luca.</h2>'),
('<p>Vivo in <strong>provincia di Ravenna</strong> e nel tempo libero costruisco siti web e piccoli gestionali.</p>','<p>Vivo en la <strong>provincia de Rávena, en Italia</strong>, y en mi tiempo libre construyo sitios web y pequeños paneles de gestión.</p>'),
("<p>Mi piace capire come uno strumento può diventare davvero utile nella vita di tutti i giorni: un'agenda di appuntamenti, un archivio clienti, un calendario di eventi. Per sviluppare uso strumenti moderni, compresa l'intelligenza artificiale, e ogni progetto lo curo io dall'inizio alla fine.</p>","<p>Me gusta entender cómo una herramienta puede ser realmente útil en el día a día: una agenda de citas, un archivo de clientes, un calendario de eventos. Uso herramientas modernas, incluida la inteligencia artificial, y cuido cada proyecto yo mismo de principio a fin.</p>"),
('<p>Per curiosità o due chiacchiere sui progetti puoi scrivermi a <a href="mailto:info@lfbr.it">info@lfbr.it</a>.</p>','<p>Si tienes curiosidad o quieres charlar sobre los proyectos, escríbeme a <a href="mailto:info@lfbr.it">info@lfbr.it</a>.</p>'),
("<li><b>Dati di fantasia</b><span>attività, persone e numeri sono inventati</span></li>","<li><b>Datos ficticios</b><span>negocios, personas y cifras son inventados</span></li>"),
('<li><b>Leggeri e veloci</b><span>caratteri ospitati sul sito, niente servizi esterni</span></li>','<li><b>Ligeros y rápidos</b><span>fuentes alojadas en el sitio, sin servicios externos</span></li>'),
('<li><b>Pensati per il telefono</b><span>siti veloci, che si leggono bene ovunque</span></li>','<li><b>Pensados para el móvil</b><span>sitios rápidos que se leen bien en cualquier parte</span></li>'),
('<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacy</a> · Le attività nei progetti sono di fantasia.</footer>','<footer>© 2026 LFBR · <a href="mailto:info@lfbr.it">info@lfbr.it</a> · <a href="privacy.html">Privacidad</a> · Los negocios de los proyectos son ficticios.</footer>'),
],'privacy':[
('<title>Informativa privacy — LFBR</title>','<title>Política de privacidad — LFBR</title>'),
('<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/">','<nav style="display:flex;justify-content:space-between;align-items:center"><a href="/es/">'),
('<h1>Informativa privacy</h1>','<h1>Política de privacidad</h1>'),
("<p class=\"upd\">Ai sensi dell'art. 13 del Regolamento UE 2016/679 (GDPR) · aggiornata a dicembre 2026</p>","<p class=\"upd\">Conforme al art. 13 del Reglamento UE 2016/679 (RGPD) · actualizada en diciembre de 2026. En caso de duda, prevalece la versión italiana.</p>"),
('<h2>Titolare del trattamento</h2>','<h2>Responsable del tratamiento</h2>'),
('<h2>Quali dati raccolgo</h2>','<h2>Qué datos recojo</h2>'),
('<h2>Perché li uso</h2>','<h2>Para qué los uso</h2>'),
('<h2>Come vengono trattati</h2>','<h2>Cómo se tratan</h2>'),
('<h2>Per quanto tempo</h2>','<h2>Durante cuánto tiempo</h2>'),
('<h2>I tuoi diritti</h2>','<h2>Tus derechos</h2>'),
('<p>Puoi chiedere in qualsiasi momento di accedere ai tuoi dati, correggerli, cancellarli, limitarne il trattamento, opporti o revocare il consenso, scrivendo a <a href="mailto:info@lfbr.it">info@lfbr.it</a>. Hai anche il diritto di proporre reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>','<p>Puedes pedir en cualquier momento acceder a tus datos, rectificarlos, suprimirlos, limitar su tratamiento, oponerte o retirar el consentimiento, escribiendo a <a href="mailto:info@lfbr.it">info@lfbr.it</a>. También tienes derecho a presentar una reclamación ante la autoridad italiana de protección de datos (garanteprivacy.it).</p>'),
('<h2>Cookie</h2>','<h2>Cookies</h2>'),
("<p>Questo sito non usa cookie di profilazione né strumenti di statistica. Non vengono caricate risorse da servizi esterni: anche i caratteri tipografici sono ospitati direttamente su lfbr.it.</p>","<p>Este sitio no usa cookies de perfilado ni herramientas de estadística. No se cargan recursos de servicios externos: incluso las fuentes tipográficas se alojan directamente en lfbr.it. El idioma que eliges se recuerda en el almacenamiento local de tu navegador, sin cookies de seguimiento.</p>"),
('<p>Tratto i dati che mi mandi se mi scrivi via email (il tuo indirizzo, il nome se lo indichi e il contenuto del messaggio) e quelli che inserisci nel questionario per la richiesta di un sito, che invio solo a chi me lo chiede: nome, contatti e informazioni sulla tua attività.</p>', '<p>Trato los datos que me envías si me escribes por correo (tu dirección, tu nombre si lo indicas y el contenido del mensaje) y los que introduces en el cuestionario de solicitud de sitio web, que solo envío a quien me lo pide: nombre, datos de contacto e información sobre tu negocio.</p>'),
('<p>Esclusivamente per risponderti. La base giuridica è la tua richiesta di essere ricontattato (art. 6.1.b GDPR). Non uso i dati per newsletter o pubblicità e non li cedo a terzi.</p>','<p>Únicamente para responderte. La base jurídica es tu solicitud de ser contactado (art. 6.1.b RGPD). No uso los datos para newsletters ni publicidad y no los cedo a terceros.</p>'),
("<p>La posta è gestita con Zoho Mail, che tratta i dati solo per consegnare e conservare i messaggi. Le risposte al questionario mi arrivano via email tramite il servizio FormSubmit. Questi fornitori possono trovarsi anche fuori dall'Unione Europea: in quel caso il trasferimento avviene con le garanzie previste dal GDPR.</p>", '<p>El correo se gestiona con Zoho Mail, que trata los datos solo para entregar y conservar los mensajes. Las respuestas al cuestionario me llegan por correo a través del servicio FormSubmit. Estos proveedores pueden estar fuera de la Unión Europea: en ese caso la transferencia se realiza con las garantías previstas por el RGPD.</p>'),
('<p>Conservo i messaggi per il tempo necessario a risponderti, e comunque al massimo 24 mesi.</p>','<p>Conservo los mensajes el tiempo necesario para responderte y, en todo caso, como máximo 24 meses.</p>'),

]}
# extra line in Italian privacy about language storage (idempotent)
it_priv=rd('privacy.html')
old="ospitati direttamente su lfbr.it.</p>"
if "La lingua che scegli" not in it_priv:
    it_priv=rep(it_priv,old,"ospitati direttamente su lfbr.it. La lingua che scegli viene ricordata nella memoria locale del tuo browser, senza cookie di tracciamento.</p>");wr('privacy.html',it_priv)
it_priv_for_tr=it_priv.replace(" La lingua che scegli viene ricordata nella memoria locale del tuo browser, senza cookie di tracciamento.","")
for lang in ['en','es']:
    s=localize(rd('index.html'),lang,'',T[lang]['index']);s=demo_links(s);wr(f'{lang}/index.html',s)
    s=localize(it_priv_for_tr,lang,'privacy.html',T[lang]['privacy']);wr(f'{lang}/privacy.html',s)
print("built")
