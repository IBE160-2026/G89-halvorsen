# OpenRouter – lokal nøkkellagring

## 2026-12-11 kl. 15:20 — Camilla Halvorsen

### Oppgave
Klargjøre sikker, tom lokal lagring utenfor Git for manuell innlegging av OpenRouter-nøkkel. Ikke opprette, lese, vise eller logge ekte nøkkel, aktivere live eller utføre API-kall; ingen push.

### Plan
- Undersøke eksisterende backendkontrakt og nøkkeltilgang.
- Opprette bare nødvendig ekstern lagring og kontrollere metadata/rettigheter.

### Resultat
`backend/app/generation.py` forventer eksplisitt `HTTPXAdapter(credential=..., live_authorized=...)`; adapteren leser ingen miljøvariabel eller fil automatisk. Opprettet tom fil `~/.config/ai-study-buddy/secrets/openrouter-api-key` eksklusivt uten overskriving, med eierkontroll og avvisning av symbolske lenker. Appmappen og secrets-mappen har0700; nøkkelfilen har000 og er ikke koblet til backend. Ingen ekte nøkkel opprettet eller lest. Kun metadata kontrollert: tom ordinær fil, korrekt eier/rettigheter og plassering utenfor repoet. Ingen runtimeendringer, provider-/kontotilgang eller API-kall. Bare sesjonslogg/issues committes lokalt; ingen push.

En vanlig prosess kan ikke lese000-filen, men samme macOS-bruker kan endre rettighetene. Dette er ikke full isolasjon fra Codex eller andre prosesser med samme bruker. Filen ligger utenfor repo-/Docker-input og kan ikke inngå i dette repoets vanlige Git-commit. Manuell innlegging skal skje i egen Terminal med skjult inntasting, midlertidig200 og avsluttende000, aldri i chat eller som nøkkelliteral i kommandohistorikk. Senere eksplisitt backendtilkobling krever separat håndtering av lesetilgang og eksisterende live-/kost-/overføringsporter; filens eksistens aktiverer ingenting.

Brukeren valgte deretter en enklere `.env` i prosjektroten. Opprettet filen eksklusivt med eneste linje `OPENROUTER_API_KEY=` og rettighet0600, uten å lese eksisterende nøkkelinnhold eller andre nøkkelfiler. Dette navnet er nå klargjort for lokal konfigurasjon; eksisterende backend har fortsatt ingen miljøvariabel-/dotenv-loader og forventer eksplisitt credential-injeksjon. Metadata/Git-kontroll bestod: ordinær fil,0600, ignorert av eksisterende `.gitignore` og ikke sporet av Git. Ingen runtimeendring, API-kall eller push. Den tidligere eksterne filen er urørt og trengs ikke for innlegging i `.env`. Git-ignorering hindrer vanlig add/commit; den kan overstyres med eksplisitt force-add og er ingen OS-tilgangssperre.

### Åpne punkter
- Camilla limer eventuelt inn nøkkelen etter `OPENROUTER_API_KEY=` i prosjektrotens `.env`. Senere backendinnlesing må kobles eksplisitt under eksisterende Story4.8-porter; filen aktiverer ingen livebruk. Den eldre eksterne filen er urørt og behøver ikke brukes.
