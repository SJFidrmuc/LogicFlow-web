# Web LogicFlow – www.logicflow-sim.cz

Zdroj webu simulátoru [LogicFlow](https://github.com/SJFidrmuc/LogicFlow). Stránky se píšou v Markdownu, web sestaví [Zola](https://www.getzola.org) a zveřejní GitHub Pages. Varianta pro Google Sites zůstává v návrhu webu v projektu; tento repozitář je varianta pro GitHub.

## Co se doplňuje samo

Při každém sestavení (po změně v tomto repozitáři, jednou denně a ručně přes Actions → Web → Run workflow) workflow `.github/workflows/web.yml` doplní:

| Údaj | Odkud | Kde na webu |
| --- | --- | --- |
| číslo, datum a soubory nejnovější verze | GitHub API, vydání repozitáře LogicFlow | Úvod, Stáhnout |
| plán dalších verzí a novinky | `CHANGELOG.md` a `CHANGELOG.en.md` programu (nástroj `nastroje/zmeny.py`) | Vývoj |
| katalog a soubory obvodů | repozitář LogicFlow-obvody | Knihovna obvodů |
| nápověda HTML | příloha `*-napoveda-html.zip` posledního vydání | `/napoveda/`, `/napoveda/en/` |

Po vydání nové verze tedy web není potřeba upravovat. Obrázek plánu se nepřekresluje – plán je vykreslený z přehledu změn.

## Struktura

```
config.toml              nastavení webu, navigace (extra.menu), texty šablon česky a anglicky
content/                 stránky v Markdownu; *.en.md jsou anglické verze
  _index.md              Úvod – texty jsou v hlavičce (+++), rozložení v templates/index.html
  funkce.md, stahnout.md, knihovna.md, pro-ucitele.md, vyvoj.md
  o-projektu/            O projektu a podstránka Podpořit projekt (adresa /podporit/)
templates/               šablony HTML (base.html = záhlaví a patička)
  shortcodes/            prvky použitelné v Markdownu, popis je na začátku každého souboru
static/                  styl (css/logicflow.css), skript, obrázky (obrazky/ = grafika webu FHD)
nastroje/zmeny.py        převod CHANGELOGu programu na data pro stránku Vývoj
data/                    sem workflow ukládá stažená data (v gitu nejsou)
```

### Prvky do stránek (shortcodes)

| Zápis | Co udělá |
| --- | --- |
| `{{ obrazek(soubor="snimek-navrh.png", alt="…", popisek="…") }}` | obrázek s popiskem |
| `{% funkce(nadpis="…", ikona="simulace", obrazek="snimek-simulace.png") %} text {% end %}` | sekce s ikonou a snímkem, snímky se střídají vlevo a vpravo |
| `<div class="karty">` + `{% karta(nadpis="…", ikona="zdarma") %} text {% end %}` + `</div>` | karty ve mřížce (třída `karty karty-2` = dva sloupce) |
| `{{ tlacitko(text="…", odkaz="stahnout.md") }}` | tlačítko; odkaz je stránka nebo celá adresa, `obrys=true` = světlé |
| `{{ formular(klic="formular_kontakt", text="…", nahradni="…") }}` | tlačítko s adresou z `config.toml`; bez adresy se ukáže text `nahradni` |
| `{% poznamka(nadpis="…") %} text {% end %}` | zvýrazněný rámeček, `druh="varovani"` = žlutý |
| `{{ stahnout() }}`, `{{ plan() }}`, `{{ novinky() }}`, `{{ katalog() }}` | automatické části popsané výše |
| `{{ citace() }}` | citace programu (česky ČSN ISO 690, anglicky APA) s verzí a rokem posledního vydání; datum citace doplní skript |

Odkaz na jinou stránku webu se píše `[Vývoj](@/vyvoj.md)` – Zola při sestavení ověří, že stránka existuje.

## Úprava a náhled

Nejjednodušší je upravit soubor přímo na GitHubu (tužka u souboru). Po uložení do `main` se web sám sestaví a za minutu nebo dvě je venku.

Náhled na vlastním počítači: nainstaluj [Zolu](https://www.getzola.org/documentation/getting-started/installation/) a spusť

```
python3 nastroje/zmeny.py <cesta k repozitáři LogicFlow> data   # jen pokud chceš vidět stránku Vývoj
zola serve
```

a otevři http://127.0.0.1:1111. Bez stažených dat se místo tabulek ukážou odkazy na GitHub.

## Zprovoznění (jednorázově)

1. Repozitář `SJFidrmuc/LogicFlow-web` musí být veřejný (GitHub Pages zdarma).
2. **Settings → Pages → Source: GitHub Actions.**
3. **Ověření domény:** v nastavení účtu Settings → Pages → Add a domain → `logicflow-sim.cz`. GitHub ukáže TXT záznam `_github-pages-challenge-SJFidrmuc`, zapiš ho do DNS a klikni Verify.
4. **Vlastní doména:** v tomto repozitáři Settings → Pages → Custom domain → `www.logicflow-sim.cz` → Save. Teprve potom měň DNS.
5. **DNS u registrátora:**
   - `www` → CNAME `sjfidrmuc.github.io`
   - `logicflow-sim.cz` (holá doména) → A záznamy `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (volitelně AAAA `2606:50c0:8000::153` až `2606:50c0:8003::153`) – přesměruje se sama na www.
   - `napoveda` → CNAME `sjfidrmuc.github.io` může zůstat jen tehdy, pokud nápověda dál běží i z repozitáře LogicFlow; jinak záznam smaž a v LogicFlow nastav proměnnou `NAPOVEDA_PAGES` na `false`. Nápověda je teď na `www.logicflow-sim.cz/napoveda/`.
6. Po vystavení certifikátu (do hodiny, někdy až 24 h) zaškrtni **Enforce HTTPS**.

Doménu nejde mít současně na Google Sites a na GitHubu – záznam CNAME pro `www` vede jen na jedno místo.

### Co je potřeba doplnit

- odkazy jsou na jednom místě v `config.toml` → `[extra]`: `formular_knihovna` a `formular_kontakt` (oba doplněné; prázdný odkaz = tlačítko se skryje) a `kofi`,
- **podpora projektu je zatím vypnutá** (`podpora = false`): stránka Podpořit projekt je koncept (`draft = true` v `o-projektu/podporit*.md`) a odkazy v patičce a na Úvodu se nezobrazují. Zapnutí: doplnit `kofi` a obrázek QR platby do `static/obrazky/`, v `podporit*.md` smazat řádek `draft = true` a v `config.toml` nastavit `podpora = true`,
- volitelně okamžitá obnova webu po vydání: v repozitářích LogicFlow a LogicFlow-obvody krok, který pošle `repository_dispatch` typu `obnovit-web` (potřebuje token s právem na tento repozitář). Bez něj se web obnoví nejpozději do druhého dne.

## Cookies a soukromí

Web nepoužívá cookies, analytiku ani externí služby při načtení stránky, a proto podle § 89 odst. 3 zákona č. 127/2005 Sb. nepotřebuje lištu se souhlasem. Stránka **Soukromí a cookies** (`content/soukromi*.md`, odkaz v patičce) to popisuje spolu se zpracováním údajů z formulářů. Lišta se souhlasem (opt-in, Přijmout a Odmítnout stejně výrazné, změna volby v patičce) je připravená: zapne se sama, když se v `config.toml` vyplní `analytika` – pak je potřeba doplnit i stránku Soukromí a cookies.

## Oslovení

Web návštěvníkům **vyká** (stejně jako nápověda programu).

## Licence

Kód šablon a nástrojů je pod licencí MIT (soubor LICENSE). Texty a grafika © Mgr. Stanislav Jan Fidrmuc.
