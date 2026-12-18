# Halvorsen og Fjetland – nettside

Statisk nettside for maskinutleie, publisert med GitHub Pages.

## Endre innhold

- **Telefon, e-post og maskiner:** øverst i `<script>` nederst i `index.html` (`KONTAKT` og `MASKINER`).
- **Priser:** legges inn i admin (Innstillinger → Prisliste) og vises på siden med en gang. `priser.json` er reserve og oppdateres automatisk.
- **Opptatte dager** hentes automatisk fra Google-kalenderen «H&F booking» hvert 30. minutt
  (se under). `bookinger.json` skal ikke redigeres for hånd.

## Flere bilder av en maskin

Enklest: admin → Innstillinger → **Bilder på nettsiden**. Last opp, sorter og slett per maskin.
Bildene vises etter hovedbildet med en gang.

Hovedbildet er `bilder/<maskin>.jpg`. Ekstra bilder kan også legges i en mappe med maskin-id-en:

| Maskin | Mappe |
|---|---|
| Minigraver 1,8 t | `bilder/vtw18/` |
| Minigraver 2,5 t | `bilder/vtw25/` |
| Minilaster 4WD | `bilder/vth480z/` |
| Beltedumper | `bilder/vtys50a/` |
| RC beitepusser | `bilder/vtgc500/` |

Last opp på GitHub (åpne mappa → Add file → Upload files). Bildene vises sortert på filnavn,
så kall dem gjerne `01.jpg`, `02.jpg` osv. Etter et par minutter har GitHub snudd, skalert ned
(maks 1600 px), fjernet GPS-info og oppdatert `bilder.json`. Rett fra telefonen (også .heic) går fint.


## Booking i kalenderen

Legg bookingen inn i «H&F booking» med maskinen i tittelen, f.eks.:

| Maskin | Skriv i tittelen (ett av) |
|---|---|
| Minigraver 1,8 t | `1,8 t` eller `VTW-18` |
| Minigraver 2,5 t | `2,5 t` eller `VTW-25` |
| Minilaster 4WD | `Minilaster` |
| Beltedumper | `Dumper` |
| RC beitepusser | `Beitepusser` |

Eksempel: «Minigraver 1,8 t – Ola, Karmøy». Alle dager hendelsen dekker vises som opptatt.
Bare maskin og dato publiseres – aldri navn eller detaljer.

Oppsett (én gang): Settings → Secrets and variables → Actions → New repository secret,
navn `GCAL_ICS_URL`, verdi = «Hemmelig adresse i iCal-format» fra kalenderens innstillinger.
Kjør manuelt under Actions → «Synk bookinger fra kalender» → Run workflow.
