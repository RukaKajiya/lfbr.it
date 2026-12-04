# Step 1: add language switcher, hreflang and auto-redirect to the Italian pages (idempotent)
import re,sys
root=sys.argv[1]
FLAGS={
'it':'<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="10" height="20" fill="#009246"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#ce2b37"/></svg>',
'en':'<svg viewBox="0 0 60 30" preserveAspectRatio="none" aria-hidden="true"><rect width="60" height="30" fill="#012169"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#C8102E" stroke-width="3"/><path d="M30,0 V30 M0,15 H60" stroke="#fff" stroke-width="10"/><path d="M30,0 V30 M0,15 H60" stroke="#C8102E" stroke-width="6"/></svg>',
'es':'<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#aa151b"/><rect y="5" width="30" height="10" fill="#f1bf00"/></svg>'}
NAMES={'it':'Italiano','en':'English','es':'Español'}
def switcher(cur,page=''):
    out='<div class="langs" role="navigation" aria-label="Lingua / Language / Idioma">'
    for l in ['it','en','es']:
        href=('/' if l=='it' else f'/{l}/')+page
        out+=f'<a href="{href}" hreflang="{l}" lang="{l}" data-l="{l}" title="{NAMES[l]}"{" aria-current=\"true\"" if l==cur else ""}>{FLAGS[l]}<span class="sr">{NAMES[l]}</span></a>'
    return out+'</div>'
CSS='.langs{display:flex;gap:.35rem;align-items:center}.langs a{display:block;width:26px;height:18px;border-radius:4px;overflow:hidden;opacity:.55;outline:1px solid rgba(255,255,255,.15);transition:opacity .15s,transform .15s}.langs a:hover{opacity:1;transform:translateY(-1px)}.langs a[aria-current]{opacity:1;outline:2px solid var(--acc,#7cf2b4)}.langs svg{width:100%;height:100%;display:block}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}'
SAVE='<script>document.querySelectorAll(".langs a").forEach(function(a){a.addEventListener("click",function(){try{localStorage.setItem("lfbr_lang",a.dataset.l)}catch(e){}})});</script>'
REDIR='<script>(function(){try{if(/bot|crawl|spider|slurp|lighthouse|preview/i.test(navigator.userAgent))return;var s=localStorage.getItem("lfbr_lang");var l=s;if(!l){var b=((navigator.languages&&navigator.languages[0])||navigator.language||"it").slice(0,2).toLowerCase();l=b==="it"?"it":b==="es"?"es":"en"}var p=location.pathname.replace(/^\\/(en|es)\\//,"/");if(l!=="it")location.replace("/"+l+p+location.hash)}catch(e){}})();</script>'
def hreflang(page):
    return ''.join(f'<link rel="alternate" hreflang="{l}" href="https://lfbr.it{"/" if l=="it" else "/"+l+"/"}{page}">' for l in ['it','en','es'])+f'<link rel="alternate" hreflang="x-default" href="https://lfbr.it/{page}">'
