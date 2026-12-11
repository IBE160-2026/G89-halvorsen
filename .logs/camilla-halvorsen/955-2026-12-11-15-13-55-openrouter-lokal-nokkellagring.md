# OpenRouter – lokal nøkkellagring

## 2026-12-11 kl. 15:13 — Camilla Halvorsen

### Oppgave
Klargjøre sikker, tom lokal lagring utenfor Git for manuell innlegging av OpenRouter-nøkkel. Ikke opprette, lese, vise eller logge ekte nøkkel, aktivere live eller utføre API-kall; ingen push.

### Plan
- Undersøke eksisterende backendkontrakt og nøkkeltilgang.
- Opprette bare nødvendig ekstern lagring og kontrollere metadata/rettigheter.

### Resultat
`backend/app/generation.py` forventer eksplisitt `HTTPXAdapter(credential=..., live_authorized=...)`; adapteren leser ingen miljøvariabel eller fil automatisk. Opprettet tom fil `~/.config/ai-study-buddy/secrets/openrouter-api-key` eksklusivt uten overskriving, med eierkontroll og avvisning av symbolske lenker. Appmappen og secrets-mappen har0700; nøkkelfilen har000 og er ikke koblet til backend. Ingen ekte nøkkel opprettet eller lest. Kun metadata kontrollert: tom ordinær fil, korrekt eier/rettigheter og plassering utenfor repoet. Ingen runtimeendringer, provider-/kontotilgang eller API-kall. Bare sesjonslogg/issues committes lokalt; ingen push.

En vanlig prosess kan ikke lese000-filen, men samme macOS-bruker kan endre rettighetene. Dette er ikke full isolasjon fra Codex eller andre prosesser med samme bruker. Filen ligger utenfor repo-/Docker-input og kan ikke inngå i dette repoets vanlige Git-commit. Manuell innlegging skal skje i egen Terminal med skjult inntasting, midlertidig200 og avsluttende000, aldri i chat eller som nøkkelliteral i kommandohistorikk. Senere eksplisitt backendtilkobling krever separat håndtering av lesetilgang og eksisterende live-/kost-/overføringsporter; filens eksistens aktiverer ingenting.

### Åpne punkter
- Camilla legger eventuelt inn nøkkelen manuelt i egen Terminal. Nøkkelfilen skal fortsatt være lesesperret og uten automatisk backendtilkobling; før senere livebruk må operatøren håndtere nøkkelinnlesing eksplisitt under de eksisterende, fortsatt uavklarte liveportene i Story4.8.
