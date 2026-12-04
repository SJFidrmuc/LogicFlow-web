+++
title = "Funkce"
description = "Co LogicFlow umí: kreslení schémat, režim simulace, hradla, klopné obvody, funkční bloky, podobvody, knihovny prvků, časový diagram, pravdivostní tabulka a export obrázků."
[extra]
nadpis = "Co LogicFlow umí"
podnadpis = "Číslicová technika od hradel po čítače, registry a vlastní knihovny prvků"
+++

LogicFlow pokrývá číslicovou techniku od základních hradel po čítače, registry a vlastní knihovny prvků. Přehled odpovídá vydané verzi 0.4, co přibude dál, ukazuje stránka [Vývoj](@/vyvoj.md).

{% funkce(nadpis="Kreslení schémat", ikona="znacky", obrazek="snimek-navrh.png", alt="Pracovní plocha Návrh s kontextovou nabídkou ve schématu") %}
Součástky přidáte z Knihovny součástek, nabídkou <kbd>Shift</kbd>+<kbd>A</kbd> nebo **pravým tlačítkem** přímo do místa ve schématu, vodič nakreslíte tažením z vývodu. Kontextová nabídka nabízí u každé součástky to, co se s ní dá dělat – přepnout, změnit počet vstupů, otočit, duplikovat, smazat. Výběr jde **kopírovat a vložit** (<kbd>Ctrl</kbd>+<kbd>C</kbd> / <kbd>Ctrl</kbd>+<kbd>V</kbd>) i mezi dvěma projekty a vše vrátit přes Zpět a Znovu.

Značky odpovídají ČSN EN 60617-12, takže vypadají stejně jako v učebnici: obdélník se symbolem (&, ≥1, =1) a negace indikátorem negace. Americké tvarové značky podle ANSI/IEEE Std 91 zapnete v nabídce Zobrazit → Značky.
{% end %}

{% funkce(nadpis="Součástky", ikona="pamet") %}
- **Vstupy:** přepínač, tlačítko, konstanty 0 a 1, napájení **VCC** a zem **GND**, generátor hodin 0,1–100 Hz
- **Hradla:** BUF, NOT, AND, OR, NAND, NOR, XOR, XNOR se 2 až 8 vstupy
- **Klopné obvody:** RS, D řízený úrovní, D, JK a T řízené náběžnou nebo sestupnou hranou, s výstupy Q a Q̄
- **Funkční bloky:** multiplexor, dekodér a demultiplexor, prioritní kodér, sčítačka, komparátor, převodník BCD na 7 segmentů, čítač nahoru i dolů, registr a posuvný registr s nastavitelným počtem bitů
- **Výstupy:** LED v pěti barvách, LED s anodou a katodou (svítí jako skutečná dioda), sedmisegmentovka, hexadecimální displej

U každého funkčního bloku si klávesou <kbd>Tab</kbd> prohlédnete jeho **vnitřní zapojení z hradel** – čítač až po klopný obvod D ze šesti hradel NAND – a můžete ho i krokovat.
{% end %}

{% funkce(nadpis="Režim úprav a režim simulace", ikona="simulace", obrazek="snimek-simulace.png", alt="Režim simulace s časovým diagramem čítače") %}
Jako v DigitalWorks: klávesou <kbd>F5</kbd> spustíte simulaci a schéma se zamkne, takže ho žák omylem nerozbije – fungují jen přepínače, tlačítka a hodiny. <kbd>Esc</kbd> vrátí k úpravám a stav obvodu zůstane.

Simulace počítá se zpožděním hradel. Vodiče s logickou 1 svítí, kromě hodnot 0 a 1 program rozlišuje neurčitou hodnotu X (kolize) a nepřipojený vstup Z, pozná kmitající obvod i **zkrat napájení**. Simulaci zpomalíte až na desetinu nebo zrychlíte desetkrát, krokujete po jednotlivých hranách hodin nebo celých periodách a časový diagram průběžně kreslí vstupy a výstupy.
{% end %}

{% funkce(nadpis="Podobvody a knihovny prvků", ikona="podobvody", obrazek="snimek-podobvody.png", alt="Úplná sčítačka složená ze dvou podobvodů") %}
Hotový obvod použijete jako blok v jiném obvodu – například dvě poloviční sčítačky složíte do úplné. Podobvod vznikne i **z vybrané části schématu** (<kbd>Ctrl</kbd>+<kbd>G</kbd>) nebo **importem jiného souboru** (<kbd>Ctrl</kbd>+<kbd>I</kbd>). Klávesou <kbd>Tab</kbd> do něj vstoupíte a vrátíte se zpět. Celý projekt je v jednom souboru, takže se dobře odevzdává.

**Knihovny prvků:** program obsahuje výukovou knihovnu *Číslicová technika – výukové prvky* s 36 zapojeními (hradla z NAND a NOR, multiplexory, převodníky Grayova kódu, sčítačky, čítače, semafor, alarm…). Vlastní podobvody si uložíte do **osobní knihovny** nebo do **sdílené složky** pro celou třídu (síť, OneDrive) a vložíte je do kteréhokoli projektu.
{% end %}

{% funkce(nadpis="Analýza", ikona="tabulka", obrazek="snimek-analyza.png", alt="Pracovní plocha Analýza s pravdivostní tabulkou") %}
Pravdivostní tabulku program spočítá sám: vyzkouší všechny kombinace vstupů a zapíše výstupy. Žák si tak ověří, že jeho zapojení odpovídá zadání. Tabulku zkopírujete jako text do Wordu nebo do tabulkového procesoru.
{% end %}

{% funkce(nadpis="Obrázky do pracovních listů a světlý motiv", ikona="bez-instalace", obrazek="snimek-svetly.png", alt="LogicFlow ve světlém motivu") %}
Schéma nebo jeho výběr uložíte jako **obrázek PNG nebo SVG** (<kbd>Ctrl</kbd>+<kbd>E</kbd>) – ve světlém vzhledu pro dokumenty, v odstínech šedi pro tisk, v rozlišení až 300 DPI – nebo ho rovnou zkopírujete do schránky a vložíte do Wordu či PowerPointu.

**Světlý motiv** se hodí na projektor ve světlé třídě; program může motiv přepínat i podle systému (Zobrazit → Motiv).
{% end %}

{% funkce(nadpis="Prostředí, jazyky a nápověda", ikona="cesky", obrazek="snimek-napoveda.png", alt="Nápověda s obrázky zobrazená vedle schématu") %}
Okno je rozdělené na oblasti jako v Blenderu: schéma, vlastnosti, hierarchie, časový diagram nebo nápověda vedle sebe. Pracovní plochy Návrh, Simulace a Analýza přepínáte jedním kliknutím. Nápověda (<kbd>F1</kbd>) s obrázky a tabulkami provede prvním obvodem a popisuje součástky, simulaci i klávesové zkratky; je stejná jako <a href="/napoveda/" target="_blank" rel="noopener">nápověda na webu</a>.

Prostředí je česky a anglicky a další jazyky jde doplnit **jazykovými balíčky** (soubor s překladem, šablonu vytvoří program). O nové verzi vás program sám informuje (jde vypnout v Nastavení).
{% end %}

{% funkce(nadpis="Soubory a příklady", ikona="platformy") %}
Obvody se ukládají do souboru `.logicflow`, který je čitelný text (JSON) a otevře se na všech systémech. Ve **Vlastnostech obvodu** zapíšete název, autory, popis a licenci – údaje zůstanou v souboru. Program obsahuje vzorové obvody a další hotové obvody najdete v [Knihovně obvodů](@/knihovna.md).
{% end %}

{% poznamka(nadpis="Připravujeme") %}
Sběrnice do 64 bitů s třístavovým budičem a hex klávesnicí, edice Škola s nastavením učebny, rozvinutí schématu až na hradla, paměti ROM, RAM a EEPROM s hex editorem, panel nástrojů s ikonami, maticová klávesnice a LED matice, export do jazyka VHDL a obvody řady 74xx a CMOS 4000. Co vyjde ve které verzi, ukazuje [plán vývoje](@/vyvoj.md).
{% end %}
