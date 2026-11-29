+++
title = "Stáhnout"
description = "Stáhněte LogicFlow zdarma pro Windows, macOS, Linux a Raspberry Pi. Bez registrace a bez instalace."
[extra]
nadpis = "Stáhnout LogicFlow"
podnadpis = "Zdarma, bez registrace a bez instalace"
bez_vyzvy = true
+++

Stáhni soubor pro svůj systém, rozbal ho a spusť program. Tlačítko níže nabízí soubor pro systém, ze kterého web právě prohlížíš.

{{ stahnout() }}

## Jak program spustit

<div class="karty">

{% karta(nadpis="Windows") %}
Rozbal stažený soubor ZIP (pravé tlačítko → Extrahovat vše) a spusť `logicflow.exe`.
{% end %}

{% karta(nadpis="macOS") %}
Rozbal archiv dvojklikem. Při prvním spuštění klikni na `logicflow` pravým tlačítkem a zvol Otevřít, protože program zatím není podepsaný.
{% end %}

{% karta(nadpis="Linux a Raspberry Pi") %}
Rozbal archiv příkazem `tar -xzf LogicFlow-…tar.gz` a ve vzniklé složce spusť `./logicflow`. Raspberry Pi 4 nebo 5 potřebuje 64bitový Raspberry Pi OS.
{% end %}

</div>

{% poznamka(nadpis="Windows hlásí nebezpečnou aplikaci?", druh="varovani") %}
Program zatím není digitálně podepsaný, proto ho ochrana Windows SmartScreen označí jako nerozpoznanou aplikaci. Zdrojový kód je veřejný a balíčky sestavuje automaticky GitHub.

- V okně *Systém Windows ochránil váš počítač* klikni na **Další informace** a pak na **Přesto spustit**.
- Aby se upozornění neopakovalo: před rozbalením klikni na stažený ZIP pravým tlačítkem → Vlastnosti → zaškrtni **Odblokovat** → OK.

Podepsaná verze je v plánu.
{% end %}

## Další možnosti

- **Telefon a tablet:** zatím nejsou podporované, webová verze je v plánu kolem verze 1.0.
- **Ve škole:** jak program nasadit na všechny počítače v učebně, najdeš na stránce [Pro učitele](@/pro-ucitele.md).
- **Průběžné sestavení:** novinky z vývoje si můžeš vyzkoušet v [předběžném vydání z větve main](https://github.com/SJFidrmuc/LogicFlow/releases). Není určené do výuky.
- **Zdrojový kód:** program si můžeš sestavit i sám, postup je v [README na GitHubu](https://github.com/SJFidrmuc/LogicFlow#readme).
