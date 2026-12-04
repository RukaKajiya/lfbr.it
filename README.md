# lfbr.it

Sito portfolio LFBR (siti web per attività locali) con 4 siti dimostrativi.
Pubblicato con GitHub Pages. La vecchia app LFBR Travel è nel ramo `archivio-lfbr-travel`.

## Lingue
La home, la pagina di ringraziamento e la privacy esistono in italiano (radice), inglese (`en/`) e spagnolo (`es/`).
Si modifica solo la versione italiana, poi si rigenerano le altre con:

    python3 _tools/build_i18n.py .

(le frasi da tradurre sono nel file `_tools/build_i18n.py`).
