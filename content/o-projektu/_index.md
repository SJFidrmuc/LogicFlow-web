+++
title = "O projektu"
description = "Kdo LogicFlow vyvíjí, proč vznikl, licence MIT, citace a kontakt."
[extra]
nadpis = "O projektu"
podnadpis = "Kdo LogicFlow dělá a za jakých podmínek"
+++

## Proč LogicFlow vznikl

Na hodinách číslicové techniky jsme dlouho používali program DigitalWorks. Je jednoduchý a názorný, ale už se nevyvíjí a na nových systémech dělá potíže. Chtěl jsem jeho nástupce: český, zdarma, se značkami podle normy, s moderním ovládáním a s funkcemi, které potřebujeme až po paměti a programovatelné obvody. Tak vznikl LogicFlow.

## Autor

**Mgr. Stanislav Jan Fidrmuc** – učím odborné elektrotechnické předměty na SŠSE Brno, dříve odborný výcvik programování CNC a elektro. Před učitelstvím jsem devět let pracoval v technické podpoře firmy Acer.

Osobní web: [www.sjfidrmuc.cz](https://www.sjfidrmuc.cz) · ORCID: [0009-0002-2356-0935](https://orcid.org/0009-0002-2356-0935)

## Jak program vzniká

LogicFlow vyvíjím s pomocí AI asistenta [Claude](https://claude.ai) od společnosti Anthropic. Claude píše velkou část kódu, testů, nápovědy i tohoto webu podle mého zadání. Návrh programu, rozhodování o funkcích, kontrola výsledků a ověřování ve výuce jsou moje. Každá změna prochází automatickými testy a před vydáním ji vyzkouším.

## Licence a zdrojový kód

LogicFlow je otevřený software pod licencí MIT. Program smíte zdarma používat, kopírovat, upravovat a šířit, i ve škole a ve firmě; stačí zachovat informaci o autorovi a licenci. [Zdrojový kód je na GitHubu](https://github.com/SJFidrmuc/LogicFlow). Program je napsán v jazyce Rust s knihovnou egui a z jiných simulátorů (Logisim-evolution, Digital) přebírá jen nápady, ne kód.

## Jak LogicFlow citovat

Pro práce žáků a studentů:

> FIDRMUC, Stanislav Jan. *LogicFlow: simulátor logických obvodů* [software]. Verze 0.3. Brno, 2026. Dostupné z: https://www.logicflow-sim.cz

## Kontakt

Máte dotaz, nápad nebo zkušenost z výuky? Napište mi přes formulář. E-mailová adresa tak není na webu vidět a nechodí na ni spam. Jak s údaji z formuláře zacházím, popisuje stránka [Soukromí a cookies](@/soukromi.md).

{{ formular(klic="formular_kontakt", text="Napsat autorovi", nahradni="Kontaktní formulář brzy doplním. Chyby a nápady zatím můžete hlásit [na GitHubu](https://github.com/SJFidrmuc/LogicFlow/issues).") }}
