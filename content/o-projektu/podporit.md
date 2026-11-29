+++
# Koncept – stránka se zveřejní po smazání tohoto řádku a zapnutí podpora = true v config.toml.
draft = true
title = "Podpořit projekt"
description = "LogicFlow je zdarma. Pokud vám pomáhá ve výuce, můžete na jeho vývoj dobrovolně přispět."
path = "podporit"
[extra]
nadpis = "Podpořit projekt"
podnadpis = "LogicFlow je a zůstane zdarma, bez reklam a bez omezení"
bez_vyzvy = true
+++

Vyvíjím ho ve volném čase vedle učení. Pokud vám pomáhá ve výuce nebo při studiu a chcete přispět na jeho další rozvoj, budu rád za dobrovolný příspěvek. Pomůže pokrýt doménu, testovací hardware (Raspberry Pi, deska FPGA pro budoucí export do VHDL) a čas strávený vývojem.

Příspěvek je dar bez nároku na protislužbu. Program bude vždy fungovat stejně pro všechny.

<div class="karty karty-2">

{% karta(nadpis="QR platba na účet", ikona="podpora") %}
Naskenujte QR kód v bankovní aplikaci, částku zvolte sami. Bez poplatků, pro dárce z Česka.

*QR kód a číslo účtu doplním.*
{% end %}

{% karta(nadpis="Kartou přes Ko-fi", ikona="zdarma") %}
Platba kartou nebo PayPalem bez registrace, odkudkoli.

{{ formular(klic="kofi", text="Přispět přes Ko-fi", nahradni="*Odkaz doplním.*") }}
{% end %}

</div>

## Pomoct můžete i jinak

- nahlaste chybu nebo pošlete nápad ([GitHub Issues](https://github.com/SJFidrmuc/LogicFlow/issues) nebo formulář na stránce [O projektu](@/o-projektu/_index.md)),
- pošlete obvod nebo zadání úlohy do [Knihovny obvodů](@/knihovna.md),
- přeložte program do dalšího jazyka (jazykové balíčky od verze 0.4),
- doporučte LogicFlow kolegům nebo dejte projektu hvězdičku [na GitHubu](https://github.com/SJFidrmuc/LogicFlow).
