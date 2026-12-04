#!/usr/bin/env python3
"""Crea, aggiorna o elimina una bozza cifrata per l'Area clienti di lfbr.it.

Uso:
  python3 _tools/nuova_bozza.py crea  --utente pizzeria-rossi --nome "Pizzeria Rossi" --file bozza.html [--password XXXX-XXXX-XX] [--nota "testo"]
  python3 _tools/nuova_bozza.py elimina --utente pizzeria-rossi

La bozza viene cifrata con AES-256-GCM; la chiave si ricava dalla password (PBKDF2-SHA256).
Nel repository finisce solo il file cifrato area-clienti/d/<id>.json: senza la password non si legge.
La password NON viene salvata da nessuna parte: annotala e dalla al cliente.
"""
import argparse, base64, datetime, hashlib, json, os, secrets, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'area-clienti', 'd')
ITER = 250_000
ALFA = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'  # niente 0/O, 1/I/L

def file_id(utente):
    return hashlib.sha256(('lfbr:' + utente.strip().lower()).encode()).hexdigest()[:20]

def genera_password():
    s = ''.join(secrets.choice(ALFA) for _ in range(10))
    return f'{s[:4]}-{s[4:8]}-{s[8:]}'

def crea(a):
    html = open(a.file, encoding='utf-8').read()
    if '<meta name="robots"' not in html:
        html = html.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    pw = a.password or genera_password()
    payload = json.dumps({'nome': a.nome, 'html': html, 'nota': a.nota or '',
                          'data': datetime.date.today().isoformat()}, ensure_ascii=False).encode()
    salt, iv = secrets.token_bytes(16), secrets.token_bytes(12)
    key = hashlib.pbkdf2_hmac('sha256', pw.strip().encode(), salt, ITER, dklen=32)
    data = AESGCM(key).encrypt(iv, payload, None)
    os.makedirs(DIR, exist_ok=True)
    path = os.path.join(DIR, file_id(a.utente) + '.json')
    b = lambda x: base64.b64encode(x).decode()
    json.dump({'v': 1, 'iter': ITER, 'salt': b(salt), 'iv': b(iv), 'data': b(data)}, open(path, 'w'))
    print(f'Bozza pronta per {a.nome}')
    print(f'  Indirizzo:   https://lfbr.it/area-clienti/')
    print(f'  Nome utente: {a.utente.strip().lower()}')
    print(f'  Password:    {pw}')
    print(f'  File:        {os.path.relpath(path, ROOT)}')

def elimina(a):
    path = os.path.join(DIR, file_id(a.utente) + '.json')
    if os.path.exists(path):
        os.remove(path); print('Eliminata:', os.path.relpath(path, ROOT))
    else:
        print('Nessuna bozza per', a.utente); sys.exit(1)

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = p.add_subparsers(dest='cmd', required=True)
c = sp.add_parser('crea'); c.add_argument('--utente', required=True); c.add_argument('--nome', required=True)
c.add_argument('--file', required=True); c.add_argument('--password'); c.add_argument('--nota')
e = sp.add_parser('elimina'); e.add_argument('--utente', required=True)
a = p.parse_args()
crea(a) if a.cmd == 'crea' else elimina(a)
