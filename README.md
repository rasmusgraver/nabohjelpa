# Nabohjelpa

Nettside for et lite nabolagsprosjekt: naboer som har noe stående hjelpes av naboer som har tid. Ingen betaling gjennom tjenesten, ingen gebyrer, ingen rapportering.

Statisk HTML og CSS. Ingen byggesteg, ingen rammeverk, ingen avhengigheter utover Google Fonts.

## Kjøre lokalt

```
python3 -m http.server 8000
```

Åpne <http://localhost:8000>.

## Før publisering

Søk etter `[` og fyll inn:

- `[telefon]` / `+47XXXXXXXX` — telefonnummer, i header, CTA og footer
- `[navn]` — hvem som står bak
- `[område]` — kommune eller bydel
- `[velnavn]` — vellets navn
- `post@example.no` — e-postadresse i CTA-lenken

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
