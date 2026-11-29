+++
title = "Funkce"
description = "Co LogicFlow umí: kreslení schémat, hradla, klopné obvody, funkční bloky, podobvody, simulace, časový diagram a pravdivostní tabulka."
[extra]
nadpis = "Co LogicFlow umí"
podnadpis = "Číslicová technika od hradel po čítače, registry a vlastní bloky"
+++

LogicFlow pokrývá číslicovou techniku od základních hradel po čítače, registry a vlastní bloky. Přehled níže odpovídá vydané verzi, novinky z vývoje najdete na stránce [Vývoj](@/vyvoj.md).

{% funkce(nadpis="Kreslení schémat", ikona="znacky", obrazek="snimek-navrh.png", alt="Pracovní plocha Návrh s kreslením schématu") %}
Součástky přidáte z Knihovny součástek nebo nabídkou <kbd>Shift</kbd>+<kbd>A</kbd>, vodič nakreslíte tažením z vývodu. Při přesunu součástky se vodiče samy přepojí. Schéma jde přibližovat, otáčet součástky, duplikovat výběr a vše vrátit přes Zpět a Znovu.

Značky odpovídají ČSN EN 60617-12, takže vypadají stejně jako v učebnici: obdélník se symbolem (&, ≥1, =1) a negace indikátorem negace. Americké tvarové značky podle ANSI/IEEE Std 91 zapnete v nabídce Zobrazit → Značky.
{% end %}

{% funkce(nadpis="Součástky", ikona="pamet") %}
- **Vstupy:** přepínač, tlačítko, konstanty 0 a 1, generátor hodin 0,2–10 Hz
- **Hradla:** BUF, NOT, AND, OR, NAND, NOR, XOR, XNOR se 2 až 8 vstupy
- **Klopné obvody:** RS, D řízený úrovní, D, JK a T řízené náběžnou nebo sestupnou hranou, s výstupy Q a Q̄
- **Funkční bloky:** multiplexor, dekodér a demultiplexor, prioritní kodér, sčítačka, komparátor, převodník BCD na 7 segmentů, čítač nahoru i dolů, registr a posuvný registr s nastavitelným počtem bitů
- **Výstupy:** LED, sedmisegmentovka, hexadecimální displej
{% end %}

{% funkce(nadpis="Podobvody", ikona="podobvody", obrazek="snimek-podobvody.png", alt="Úplná sčítačka složená ze dvou podobvodů") %}
Hotový obvod použijete jako blok v jiném obvodu, například dvě poloviční sčítačky složíte do úplné. Vstupy podobvodu tvoří jeho přepínače, výstupy jeho LED. Klávesou <kbd>Tab</kbd> otevřete podobvod a vrátíte se zpět. Celý projekt včetně podobvodů je v jednom souboru, takže se dobře odevzdává.
{% end %}

{% funkce(nadpis="Simulace", ikona="simulace", obrazek="snimek-simulace.png", alt="Simulace čítače s časovým diagramem") %}
Simulace běží v reálném čase a počítá se zpožděním hradel. Vodiče s logickou 1 svítí, kromě hodnot 0 a 1 program rozlišuje i neurčitou hodnotu X (např. kolize) a nepřipojený vstup Z. Pozná kmitající obvod a klopný obvod složený z hradel si pamatuje stav.

Simulaci zastavíte a krokujete po jednotlivých taktech, takže je vidět, jak signál prochází hradlo po hradle. Časový diagram průběžně kreslí vstupy a výstupy.
{% end %}

{% funkce(nadpis="Analýza", ikona="tabulka", obrazek="snimek-analyza.png", alt="Pracovní plocha Analýza s pravdivostní tabulkou") %}
Pravdivostní tabulku program spočítá sám: vyzkouší všechny kombinace vstupů a zapíše výstupy. Žák si tak ověří, že jeho zapojení odpovídá zadání.
{% end %}

{% funkce(nadpis="Prostředí a nápověda", ikona="cesky", obrazek="snimek-napoveda.png", alt="Nápověda zobrazená vedle schématu") %}
Okno je rozdělené na oblasti jako v Blenderu: schéma, vlastnosti, hierarchie, časový diagram nebo nápověda vedle sebe. Pracovní plochy Návrh, Simulace a Analýza přepínáte jedním kliknutím. Nápověda (<kbd>F1</kbd>) provede prvním obvodem a popisuje součástky, simulaci i klávesové zkratky. Prostředí je česky a anglicky. Celá nápověda je i <a href="/napoveda/" target="_blank" rel="noopener">na webu</a>.
{% end %}

{% funkce(nadpis="Soubory a příklady", ikona="bez-instalace") %}
Obvody se ukládají do souboru `.logicflow`, který je čitelný text (JSON) a otevře se na všech systémech. V programu jsou vzorové obvody: hradla, poloviční sčítačka, klopný obvod RS z hradel, klopný obvod D s hodinami, čítač 0–7, posuvný registr, multiplexor 4:1, dekadický čítač se sedmisegmentovkou a úplná sčítačka ze dvou podobvodů. Další hotové obvody najdete v [Knihovně obvodů](@/knihovna.md).
{% end %}

{% poznamka(nadpis="Připravujeme") %}
Režim úprav a simulace, knihovny prvků, sběrnice do 64 bitů s třístavovým budičem a hex klávesnicí, paměti ROM, RAM a EEPROM s hex editorem, export do jazyka VHDL a obvody řady 74xx. Co vyjde ve které verzi, ukazuje [plán vývoje](@/vyvoj.md).
{% end %}
