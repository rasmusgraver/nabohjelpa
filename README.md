# Nabohjelpa

Nettside for et lite nabolagsprosjekt: naboer som har noe stående hjelpes av naboer som har tid. Ingen betaling gjennom tjenesten, ingen gebyrer, ingen rapportering.

Statisk HTML og CSS. Ingen byggesteg, ingen rammeverk. Fonter og bilder ligger lokalt.

## Kjøre lokalt

```
python3 -m http.server 8000
```

Åpne <http://localhost:8000>.

## Kontaktinfo

Alle kontaktpunkter er fylt inn: Rasmus Graver, 976 84 323, Rasmus.graver@gmail.com, Mellom-Nes. Hvis noe endres, kan `verktoy/fyll-inn.py` kjøres på nytt:

```
python3 verktoy/fyll-inn.py --navn "…" --telefon "…" --epost "…" --stedsnavn "…"
```

## Gjenstående plassholder

`index.html:211` har `<!-- person-photo -->`: portrettet i «Hvem står bak» mangler. Legg det inn med `--bilde /sti/til/portrett.jpg` på samme kommando; bildet kopieres til `assets/portrett.jpg` og kommentaren erstattes med `<div class="person-photo">`. Uten bilde vises bare teksten.

## Struktur

```
index.html        forside: hero, slik virker det, oppgaver, hva det ikke er, skatt, kontakt
skatt.html        skattereglene, med kilder
css/style.css     all styling, ingen preprocessor
assets/hero.jpg   illustrasjon til hero
```

## Prinsipper som er bygget inn

- **Ingen prisfelt og ingen budrunde.** Prisen avtales på telefon.
- **Ingen adresse lagres.** Bare velnavn eller gate, aldri husnummer.
- **Ingen roller.** Samme person kan både trenge og gi hjelp.
- **Ingen hastesaker.** Bare ting som kan ligge og vente.
- **Ikke under 18.** For praktiske oppdrag.

## Lisens

Privat hobbyprosjekt. Illustrasjonen er laget for dette prosjektet.
