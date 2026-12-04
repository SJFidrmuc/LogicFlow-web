+++
title = "Pro učitele"
description = "LogicFlow ve výuce číslicové techniky: zdarma pro celou školu, značky podle normy, nasazení v učebně bez instalace."
[extra]
nadpis = "Pro učitele a školy"
podnadpis = "Simulátor, který vznikl přímo pro výuku číslicové techniky"
+++

LogicFlow vznikl přímo pro výuku číslicové techniky na střední škole. Učím odborné elektrotechnické předměty na SŠSE Brno a chtěl jsem nástupce osvědčeného programu DigitalWorks, který bude česky, zdarma, s evropskými značkami a poběží na školních počítačích i doma u žáků.

## Proč se hodí do výuky

<div class="karty karty-2">

{% karta(nadpis="Zdarma pro celou školu", ikona="zdarma") %}
Licence MIT dovoluje program používat, kopírovat a šířit bez omezení. Žáci si ho legálně nainstalují i doma.
{% end %}

{% karta(nadpis="Značky podle normy", ikona="znacky") %}
Schémata vypadají stejně jako v učebnicích a v dokumentaci podle ČSN EN 60617-12.
{% end %}

{% karta(nadpis="Vidím, jak to funguje", ikona="simulace") %}
Krokování po taktech, časový diagram a hodnoty X a Z ukazují děje, které na stavebnici vidět nejsou.
{% end %}

{% karta(nadpis="Jeden soubor k odevzdání", ikona="podobvody") %}
Celý projekt včetně podobvodů je v jednom souboru `.logicflow`, který žák odešle například přes Teams nebo Classroom.
{% end %}

{% karta(nadpis="Simulace se schématu nedotkne", ikona="tabulka") %}
V režimu simulace (F5) je schéma zamčené jako v DigitalWorks – žák ho při zkoušení omylem nerozbije.
{% end %}

{% karta(nadpis="Obrázky do pracovních listů", ikona="bez-instalace") %}
Schéma se uloží jako PNG nebo SVG ve světlém vzhledu, nebo se zkopíruje rovnou do Wordu. Pravdivostní tabulka jde zkopírovat jako text.
{% end %}

</div>

## Nasazení v učebně

- **Bez instalace:** stačí rozbalit složku na lokální disk nebo na síťovou jednotku a vytvořit zástupce. Program nepotřebuje práva správce ani Javu.
- **Varování Windows:** dokud program není podepsaný, může ho správce sítě povolit pro všechny počítače najednou.
- **Raspberry Pi:** běží na Raspberry Pi 4 a 5 s 64bitovým Raspberry Pi OS, takže jde vybavit levnou učebnu nebo laboratoř.
- **Jazyk a značky:** program se při prvním spuštění nastaví podle systému (česky v českém a slovenském prostředí), ručně se přepne v nabídce Zobrazit.
- **Sdílené knihovny pro třídu:** v Nastavení přidáte sdílenou složku (síťový disk, OneDrive) – prvky, které do ní uložíte, mají žáci hned v Knihovně součástek; složku jde nastavit jen pro čtení.
- **Světlý motiv na projektor:** Zobrazit → Motiv → Světlý.
- **Aktualizace:** program jednou denně zjistí, zda je nová verze (nic neodesílá); v učebně jde kontrolu vypnout v Nastavení.

## Jak ho používám v hodinách

<div class="sloupce">
<div>

### Výklad
Obvod kreslím na projektoru před třídou a krokováním ukazuji, jak signál prochází.

</div>
<div>

### Cvičení
Žáci navrhnou zapojení podle zadání a pravdivostní tabulkou si sami ověří správnost.

</div>
<div>

### Příprava na měření
Zapojení nejdřív odladí v simulátoru a potom ho postaví na stavebnici s obvody 74xx.

</div>
</div>

## Náměty úloh

Booleova algebra a minimalizace · převod funkce na NAND nebo NOR · poloviční a úplná sčítačka · komparátor · multiplexor a dekodér · kodér a dekodér Grayova kódu · klopné obvody RS, D, JK, T · čítač nahoru a dolů · čítač modulo N · posuvný registr · řízení výtahu · zapojení alarmu

Hotová řešení a zadání postupně přibývají v [Knihovně obvodů](@/knihovna.md).

## Co se pro školy chystá

- **Edice Škola:** nastavení učebny se zamykáním a školní knihovny (učitelská a výměnná složka třídy).
- **Sběrnice** a **rozvinutí schématu** až na hradla – žáci uvidí, z čeho se blok skládá.
- **Paměti, maticová klávesnice a LED matice** pro úlohy se skenováním a multiplexováním.
- **Export do VHDL** pro navazující výuku programovatelných obvodů.
- **Obvody řady 74xx a CMOS 4000** v pouzdrech s vývody podle katalogu – příprava na zapojování na nepájivém poli.

Jazykové balíčky (například ukrajinština nebo slovenština) jsou od verze 0.4 hotové – překlad je jeden textový soubor a šablonu vytvoří program. Pokud byste chtěli program přeložit, ozvěte se.

Ve které verzi co vyjde, ukazuje [plán vývoje](@/vyvoj.md).

## Zapojte se

Používáte LogicFlow ve výuce? Napište mi, jaké obvody a úlohy by se vám hodily. Zkušenosti z hodin přímo ovlivňují, co přibude dřív. Chyby a nápady jde hlásit i [na GitHubu](https://github.com/SJFidrmuc/LogicFlow/issues).

{{ tlacitko(text="Kontakt na autora", odkaz="o-projektu/_index.md", obrys=true) }}
