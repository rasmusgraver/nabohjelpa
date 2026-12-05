#!/usr/bin/env python3
"""Fyll inn ekte opplysninger i Nabohjelpa-sidene.

Bruk:
  python3 verktoy/fyll-inn.py --navn "Ola Nordmann" --telefon "912 34 567" \
      --epost "ola@example.no" --stedsnavn "Solbakken vel" [--bilde /sti/til.jpg]

Kjøres fra prosjektroten. Skriver til index.html, hjelper.html og skatt.html.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "hjelper.html", "skatt.html"]


def normalize_phone(raw: str) -> str:
    digits = re.sub(r"\D", "", raw)
    if digits.startswith("47") and len(digits) == 10:
        digits = digits[2:]
    if len(digits) != 8:
        sys.exit(f"Telefonnummeret må ha 8 siffer (fikk {len(digits)}): {raw!r}")
    return digits


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--navn", required=True)
    ap.add_argument("--telefon", required=True)
    ap.add_argument("--epost", required=True)
    ap.add_argument("--stedsnavn", required=True)
    ap.add_argument("--bilde", default=None)
    a = ap.parse_args()

    if "@" not in a.epost or a.epost.endswith("example.no"):
        sys.exit(f"Ugyldig e-post: {a.epost!r}")

    tel8 = normalize_phone(a.telefon)
    tel_pretty = f"{tel8[:3]} {tel8[3:5]} {tel8[5:]}"
    tel_href = f"+47{tel8}"

    replaced = 0
    for name in PAGES:
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        before = text
        text = text.replace("+47XXXXXXXX", tel_href)
        text = text.replace("[telefon]", tel_pretty)
        text = text.replace("post@example.no", a.epost)
        text = text.replace("[stedsnavn]", a.stedsnavn)
        text = text.replace("[navn]", a.navn)
        if text != before:
            path.write_text(text, encoding="utf-8")
            replaced += 1

    if a.bilde:
        src = pathlib.Path(a.bilde).expanduser()
        if not src.is_file():
            sys.exit(f"Fant ikke bildet: {src}")
        dst = ROOT / "assets" / "portrett.jpg"
        shutil.copyfile(src, dst)
        alt = f"Portrett av {a.navn}"
        block = (
            '<div class="person-photo">\n'
            f'      <img src="assets/portrett.jpg" alt="{alt}">\n'
            "    </div>"
        )
        path = ROOT / "index.html"
        text = path.read_text(encoding="utf-8")
        if "<!-- person-photo -->" in text:
            text = text.replace("<!-- person-photo -->", block)
        elif 'class="person-photo"' not in text:
            sys.exit("Fant ingen plass for portrett i index.html")
        path.write_text(text, encoding="utf-8")

    leftovers = []
    for name in PAGES:
        text = (ROOT / name).read_text(encoding="utf-8")
        for pat in ("[navn]", "[telefon]", "[stedsnavn]", "[bilde]", "+47XXXXXXXX", "post@example.no"):
            if pat in text:
                leftovers.append(f"{name}: {pat}")

    print(f"Oppdaterte {replaced} sider. Tlf: {tel_pretty} ({tel_href})")
    if leftovers:
        print("Gjenstår:")
        for item in leftovers:
            print("  -", item)
        sys.exit(1)
    print("Ingen plassholdere igjen.")


if __name__ == "__main__":
    main()
