#!/usr/bin/env python3
"""Převede odkazy na vlastní web v sestaveném HTML na odkazy od kořene webu.

Použití: python3 nastroje/odkazy.py public https://www.logicflow-sim.cz

Zola píše všechny odkazy celou adresou (https://www.logicflow-sim.cz/css/…). Dokud GitHub
nevystaví certifikát, běží web jen přes http a prohlížeč by styl, obrázky ani odkazy přes
https nenačetl. Odkazy od kořene (/css/…) fungují s http i https a na jakékoli doméně.
Celé adresy zůstávají tam, kde jsou potřeba: <link rel="alternate" hreflang>, meta og:*, sitemap
a odkazy s atributem data-cela-adresa (např. adresa webu v citaci). Odkaz na samotnou adresu
webu bez lomítka se převede na "/".
"""
import re
import sys
from pathlib import Path

ZNACKA = re.compile(r"<(a|img|script|link)\b[^>]*>", re.IGNORECASE)


def main() -> None:
    slozka, zaklad = Path(sys.argv[1]), sys.argv[2].rstrip("/")
    varianty = [zaklad, zaklad.replace("/", "&#x2F;")]
    atribut = re.compile(r'\b(href|src)="(' + "|".join(re.escape(v) for v in varianty) + r')(?=/|&#x2F;|")')

    def uprav(m: re.Match) -> str:
        znacka = m.group(0)
        if 'rel="alternate"' in znacka or "data-cela-adresa" in znacka:
            return znacka
        znacka = atribut.sub(lambda a: f'{a.group(1)}="', znacka).replace('="&#x2F;', '="/')
        return re.sub(r'\b(href|src)=""', r'\1="/"', znacka)

    pocet = 0
    for soubor in slozka.rglob("*.html"):
        if soubor.parts[len(slozka.parts)] == "napoveda":
            continue  # nápověda z mdBooku má vlastní relativní odkazy
        text = soubor.read_text(encoding="utf-8")
        novy = ZNACKA.sub(uprav, text)
        if novy != text:
            soubor.write_text(novy, encoding="utf-8")
            pocet += 1
    print(f"odkazy od kořene: upraveno {pocet} souborů")


if __name__ == "__main__":
    main()
