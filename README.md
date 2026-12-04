# lfbr.it

Sito portfolio LFBR (siti web per attività locali) con 4 siti dimostrativi.
Pubblicato con GitHub Pages. La vecchia app LFBR Travel è nel ramo `archivio-lfbr-travel`.

## Lingue
La home, la pagina di ringraziamento e la privacy esistono in italiano (radice), inglese (`en/`) e spagnolo (`es/`).
Si modifica solo la versione italiana, poi si rigenerano le altre con:

    python3 _tools/build_i18n.py .

(le frasi da tradurre sono nel file `_tools/build_i18n.py`).

## Caratteri
I caratteri sono ospitati in `fonts/` (file woff2 + `fonts.css`), licenza SIL OFL 1.1 (`fonts/LICENZE.txt`). Nessuna pagina carica Google Fonts.

## Area clienti (bozze private)
`lfbr.it/area-clienti/` mostra a ogni cliente la sua bozza dopo l'accesso. Le bozze sono cifrate (AES-256-GCM, chiave ricavata dalla password con PBKDF2): nel repository pubblico c'è solo il file cifrato.

    python3 _tools/nuova_bozza.py crea --utente pizzeria-rossi --nome "Pizzeria Rossi" --file bozza.html
    python3 _tools/nuova_bozza.py elimina --utente pizzeria-rossi

La password viene generata e stampata una sola volta: non è salvata da nessuna parte. Nella bozza usa percorsi assoluti (es. /fonts/fonts.css).
Account di prova: utente `demo`, password `demo2026`.
