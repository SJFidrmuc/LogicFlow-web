#!/usr/bin/env python3
"""Převede CHANGELOG.md a CHANGELOG.en.md z repozitáře LogicFlow na data pro stránku Vývoj.

Použití: python3 nastroje/zmeny.py <složka s CHANGELOGy> <výstupní složka data>

Vytvoří data/zmeny.cs.json a data/zmeny.en.json:
  {"vydane": [{"verze", "datum", "odkaz", "text"}],   # od nejnovější, text v Markdownu
   "plan":   [{"verze", "termin", "polozky": [...]}],  # verze je číslo nebo nadpis („Kolem verze 1.0…“)
   "plan_uvod": "..."}
Sekce Nevydáno se vynechá – na web patří jen vydané verze a plán.
Relativní odkazy (CONTRIBUTING.md, docs/…) se přepíšou na GitHub.
"""
import json
import re
import sys
from pathlib import Path

REPO = "https://github.com/SJFidrmuc/LogicFlow"
NADPIS_VERZE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]\s*[–-]\s*(\S+)")
NADPIS_PLANU = re.compile(r"^## (Plán dalších verzí|Roadmap)\s*$")
VERZE_PLANU = re.compile(r"^### (.+?)\s*(?:\(([^)]*)\))?\s*$")
RELATIVNI = re.compile(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)")
DEFINICE_ODKAZU = re.compile(r"^\[([^\]]+)\]:\s*(\S+)")


def odkazy(text: str) -> str:
    return RELATIVNI.sub(lambda m: f"]({REPO}/blob/main/{m.group(1)})", text)


def preved(soubor: Path) -> dict:
    vydane, plan, plan_uvod = [], [], []
    rezim, aktualni, definice = None, None, {}
    for radek in soubor.read_text(encoding="utf-8").splitlines():
        m = DEFINICE_ODKAZU.match(radek)
        if m:
            definice[m.group(1)] = m.group(2)
            continue
        if radek.startswith("## "):
            m = NADPIS_VERZE.match(radek)
            if m:
                rezim = "vydana"
                aktualni = {"verze": m.group(1), "datum": m.group(2), "radky": []}
                vydane.append(aktualni)
            elif NADPIS_PLANU.match(radek):
                rezim, aktualni = "plan", None
            else:
                rezim, aktualni = None, None  # Nevydáno / Unreleased a jiné sekce
            continue
        if rezim == "vydana":
            # Podnadpisy Přidáno / Opraveno o úroveň níž, ať sedí pod nadpis verze na webu.
            aktualni["radky"].append("#" + radek if radek.startswith("### ") else radek)
        elif rezim == "plan":
            m = VERZE_PLANU.match(radek)
            if m:
                aktualni = {"verze": m.group(1), "termin": m.group(2) or "", "polozky": []}
                plan.append(aktualni)
            elif aktualni is None:
                if radek.strip():
                    plan_uvod.append(radek)
            elif radek.startswith("- "):
                aktualni["polozky"].append(odkazy(radek[2:]))
            elif radek.startswith("  ") and aktualni["polozky"]:
                aktualni["polozky"][-1] += " " + radek.strip()
    for v in vydane:
        v["text"] = odkazy("\n".join(v.pop("radky")).strip())
        # Odkaz jen u verzí, které mají vydání na GitHubu (definice odkazu míří na releases/tag).
        url = definice.get(v["verze"], "")
        v["odkaz"] = url if "/releases/tag/" in url else ""
    return {"vydane": vydane, "plan": plan, "plan_uvod": " ".join(plan_uvod)}


def main() -> None:
    zdroj, cil = Path(sys.argv[1]), Path(sys.argv[2])
    cil.mkdir(parents=True, exist_ok=True)
    for jazyk, nazev in (("cs", "CHANGELOG.md"), ("en", "CHANGELOG.en.md")):
        data = preved(zdroj / nazev)
        if not data["vydane"] or not data["plan"]:
            sys.exit(f"{nazev}: nenašel jsem vydané verze nebo plán – změnil se formát přehledu změn?")
        (cil / f"zmeny.{jazyk}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{nazev}: {len(data['vydane'])} verzí, plán {len(data['plan'])} milníků")


if __name__ == "__main__":
    main()
