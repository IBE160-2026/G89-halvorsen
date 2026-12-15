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

- Oppfølging 14. desember: README er videre forenklet med prosjektoverskrift, medlem, utvidet appbeskrivelse, kort brukerreise, fase-/statustabell, prosesslenker, mappestruktur og kjente begrensninger. Bare Home vises i README; nytt ubeskåret bilde er 2400 × 1767. De tre andre allerede opprettede demobildene er fortsatt i docs/images/, men brukes ikke i README. 27 lokale lenker/bilder og bevarte ankerlenker er kontrollert. Historiske leveranse-/evalueringsdokumenter er presisert, siste pilotstatus lenkes til Story 4.8-loggen, og Check session-hjelp er lagt til.
- Product Brief er satt til final etter uttrykkelig eierinstruks, med oppdateringsdato 2026-12-14; README-statusen er samordnet. Brukeren har nå bedt om commit av alle nye endringer med meldingen «Oppdater README». Kontrollert omfang er README, Product Brief og fire faktiske demobilder. Ingen appkode, .env, nøkler, API-kall eller push inngår. git diff --check består. Loggen committes separat etter prosjektregelen før den forespurte innholdscommiten.

- Publisering 14. desember: Innholdscommit `71135a3` («Oppdater README») er opprettet med README, Product Brief og fire demobilder; arbeidsmappen er ren. Brukeren har uttrykkelig bedt om push til GitHub. Mål er `origin/main` i `IBE160-2026/G89-halvorsen`; de fire ventende committene er `fa8961a`, `9121ed7`, `6d96349` og `71135a3`, i tillegg til denne påkrevde loggoppdateringen. Push utføres etter loggcommiten, og lokal HEAD kontrolleres mot GitHub etterpå. Ingen API-nøkler, private originaler, appkode eller KI-kall inngår.

### Åpne punkter
Ingen nye produktpunkter. Tidligere uverifiserte live-, plattform- og kvalitetspunkter i issues.md består.


## 2026-12-15 kl. 10:12 — Camilla Halvorsen

### Oppgave
Se over README for om sensor kan starte appen og teste hovedfunksjonene. Presiser kort under prosjektstatus at Summary, Quiz og Flashcards har fungert med ekte KI i nettleseren, mens full kvalitetsevaluering gjenstår.

### Plan
Sammenlign installasjonskommandoer og versjoner med pyproject.toml, frontend/package.json og main.py. Kontroller knappnavn/kildevisning mot komponentene og live-påstanden mot eierens manuelle testrapport. Bevar brukerens eksisterende README-endring og gjør små presiseringer.

### Resultat
README dekker nødvendige verktøy, prosjektmappe, installasjon/bygging, standardserver/URL, stopp/portfeil og lagret Home→Summary→Quiz→Flashcards, samt språk/detaljnivå, kildevisning, økt og restart. Ingen vesentlig mangel for sensorens anbefalte nøkkelfrie demotest ble funnet ved sammenligning med koden. Live-modus krever fortsatt eget privat oppsett, som README opplyser om; en fersk nedlasting er ikke ferdig live-konfigurert.

La inn en kort presisering direkte under Prosjektstatus om eierens vellykkede ekte KI-generering av alle tre funksjoner og gjenstående full kvalitetsevaluering/manuell kildekontroll, med rapportlenke. La også til at View source kan prøves i Quiz etter Confirm answer og i Flashcards etter Reveal answer; dette er kontrollert i komponentene. Brukerens eksisterende overskrift «Live-modus for egne PDF-er» er bevart.

Versjonskrav, byggeskript, standard saved-oppstart og alle lokale README-lenker/bilde er kontrollert mot faktiske prosjektfiler; git diff --check består. Første hjelpekommando brukte maskinens eldre python3 uten tomllib; samme dokumentkontroll bestod med prosjektets .venv/bin/python. Ingen ny installasjon, app-/nettleser-/KI-test, nøkkellesing, API-kall eller push. Ingen appkode er endret, og ingen nye kvalitets- eller plattformresultater er påstått.

### Åpne punkter
Ingen nye fra README-gjennomgangen. Eksisterende T3-avvisning, faglig/kildebasert kvalitetsevaluering og plattform-/evalueringsgap i issues.md består.


### Oppfølging 15. desember 2026 — commit og push av README

**Oppgave:** Commit og push oppdatert README til GitHub etter uttrykkelig brukerbestilling.

**Plan:** Kontroller diff og avgrens README-commiten til README.md. Push vanlig main uten historikkomskriving, dokumenter faktisk resultat og push loggoppfølgingen separat.

**Resultat:** git diff --check bestod. README ble committet som365a8c196109d0400e7787d68cad0caeb56217ff (`docs: presiser README for sensor`), med kildevisning i Quiz/Flashcards, kort live-/kvalitetsstatus under Prosjektstatus og bevart brukerendring av live-overskriften. `git push origin main` lyktes og oppdaterte GitHub fra60030eb til365a8c1, inkludert forrige gjennomgangslogg fb6277b. Ingen andre produktfiler er endret, ingen .env-/nøkkellesing eller API-kall. Denne loggoppdateringen committes og pushes som separat oppfølging.

**Åpne punkter:** Ingen nye; tidligere dokumenterte produkt-/evalueringsgap består.
