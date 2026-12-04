+++
title = "Stáhnout"
description = "Stáhněte LogicFlow zdarma pro Windows, macOS, Linux a Raspberry Pi. Bez registrace a bez instalace."
[extra]
nadpis = "Stáhnout LogicFlow"
podnadpis = "Zdarma, bez registrace a bez instalace"
bez_vyzvy = true
+++

Stáhněte soubor pro svůj systém, rozbalte ho a spusťte program. Tlačítko níže nabízí soubor pro systém, ze kterého web právě prohlížíte.

{{ stahnout() }}

## Jak program spustit

<div class="karty">

{% karta(nadpis="Windows") %}
Rozbalte stažený soubor ZIP (pravé tlačítko → Extrahovat vše) a spusťte `logicflow.exe`.
{% end %}

{% karta(nadpis="macOS") %}
Rozbalte archiv dvojklikem. Při prvním spuštění klikněte na `logicflow` pravým tlačítkem a zvolte Otevřít, protože program zatím není podepsaný.
{% end %}

{% karta(nadpis="Linux a Raspberry Pi") %}
Rozbalte archiv příkazem `tar -xzf LogicFlow-…tar.gz` a ve vzniklé složce spusťte `./logicflow`. Raspberry Pi 4 nebo 5 potřebuje 64bitový Raspberry Pi OS.
{% end %}

</div>

{% poznamka(nadpis="Windows hlásí nebezpečnou aplikaci?", druh="varovani") %}
Program zatím není digitálně podepsaný, proto ho ochrana Windows SmartScreen označí jako nerozpoznanou aplikaci. Zdrojový kód je veřejný a balíčky sestavuje automaticky GitHub.

- V okně *Systém Windows ochránil váš počítač* klikněte na **Další informace** a pak na **Přesto spustit**.
- Aby se upozornění neopakovalo: před rozbalením klikněte na stažený ZIP pravým tlačítkem → Vlastnosti → zaškrtněte **Odblokovat** → OK.

Podepsaná verze je v plánu.
{% end %}

## Další možnosti

- **Telefon a tablet:** zatím nejsou podporované, webová verze je v plánu kolem verze 1.0.
- **Ve škole:** jak program nasadit na všechny počítače v učebně, najdete na stránce [Pro učitele](@/pro-ucitele.md).
- **Aktualizace:** od verze 0.4 program sám jednou denně zjistí, zda vyšla nová verze, a nabídne stažení (vypíná se v Nastavení).
- **Starší verze:** všechna vydání pro všechny systémy jsou v [archivu verzí](https://sjfidrmuc.github.io/LogicFlow/vydani/).
- **Průběžné sestavení:** novinky z vývoje si můžete vyzkoušet v [předběžném vydání z větve main](https://github.com/SJFidrmuc/LogicFlow/releases/tag/prubezne). Není určené do výuky.
- **Zdrojový kód:** program si můžete sestavit i sami, postup je v [README na GitHubu](https://github.com/SJFidrmuc/LogicFlow#readme).
