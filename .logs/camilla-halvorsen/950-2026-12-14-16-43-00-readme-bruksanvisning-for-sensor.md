# README – bruksanvisning for sensor

## 2026-12-14 kl. 16:43 — Camilla Halvorsen

### Oppgave
Forenkle README til en norsk, trinnvis bruksanvisning for en sensor uten forkunnskaper. Anbefale den lagrede demoen uten API-nøkkel, bevare appens engelske navn og bruke faktiske skjermbilder. Ingen åpning av .env, nøkkellesing, ekte API-kall eller push.

### Plan
- Kontrollere oppstart, versjoner og brukerhandlinger mot pyproject.toml, frontend/package.json, standardserveren og komponentene.
- Følge den faktiske lagrede demoen i Chromium, ta skjermbilder og kontrollere hele den beskrevne brukerreisen.
- Skrive kortere README, kontrollere lokale lenker og bevare tre innkommende ankerlenker.

### Resultat
- README er skrevet om fra 1196 til 216 linjer: installasjon, riktig prosjektmappe, kommandoer, adresse, Home → Summary → Quiz → Flashcards, kildevisning, fortsettelse, ny økt, avslutning og enkel feilsøking. Valgfri Docker-start er samlet nederst i en lukket detaljseksjon.
- Fire faktiske skjermbilder fra standarddemoen beholdes i docs/images/: demo-home.png, demo-summary.png, demo-quiz.png og demo-flashcards.png. Etter brukerens oppfølging er Source excerpts-skjermbildet og bildefilen demo-source.png fjernet; tekstforklaringen av kildevisningen er beholdt. Norwegian Bokmål/Brief og godkjent lagret demoinnhold er brukt. Ingen fixtures, simulerte providersvar eller syntetiske testresultater er brukt som dokumentasjon.
- Python 3.14.7-installasjonskommandoen er kontrollert offline. uv sync --locked er kontrollert med offline/cache-flagg. npm ci er kontrollert med offentlig pakkehenting og deretter offline fra opparbeidet cache; ordinær installasjon fullførte med varsel om valgfrie fsevents-skript. npm run build bestod med gjeldende låste versjoner. Ingen låsefiler eller appkode er endret.
- Standardserveren ble startet med uv run --locked python -m backend.app.main --port 8028. Eksisterende port 8000 ble bevart. Chromium fikk bare tilgang til denne lokale adressen. Hele lagrede brukerreisen, 10 Quiz-spørsmål, resultat/review/restart, kortsettets avslutning/restart, Home/Continue studying og New session/Cancel/Start new session ble kontrollert uten mocking. Quiz-poeng brukes ikke som kvalitetsbevis. Skjermbildene er visuelt kontrollert.
- Alle fem lokale README-lenker/bilder finnes, og tre eksisterende innkommende ankerlenker er bevart med HTML-id-er. git diff --check består. Historiske evidensregistre er ikke omskrevet til nye testbevis. Docker og Windows er ikke kjørt; README opplyser om dette og om ufullstendig verifisering av ekte KI-generering.
- Den midlertidige serveren for skjermbilder stoppes etter kontrollen. Eksisterende server på port 8000 bevares. Ingen .env eller API-nøkkel er åpnet/lest, ingen ekte KI-/konto-/token-API-kall, ingen kostnadsendring og ingen push. Offentlige installasjonssider og npm-pakker er hentet.
- Sesjonsloggen committes separat etter prosjektregelen; README og fire bilder holdes tilgjengelige som arbeidsendringer for gjennomgang.

### Åpne punkter
Ingen nye produktpunkter. Tidligere uverifiserte live-, plattform- og kvalitetspunkter i issues.md består.
