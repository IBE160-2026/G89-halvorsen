# OpenRouter – lokal nøkkellagring

## 2026-12-11 kl. 16:41 — Camilla Halvorsen

### Oppgave
Klargjøre sikker, tom lokal lagring utenfor Git for manuell innlegging av OpenRouter-nøkkel. Ikke opprette, lese, vise eller logge ekte nøkkel, aktivere live eller utføre API-kall; ingen push.

### Plan
- Undersøke eksisterende backendkontrakt og nøkkeltilgang.
- Opprette bare nødvendig ekstern lagring og kontrollere metadata/rettigheter.

### Resultat
`backend/app/generation.py` forventer eksplisitt `HTTPXAdapter(credential=..., live_authorized=...)`; adapteren leser ingen miljøvariabel eller fil automatisk. Opprettet tom fil `~/.config/ai-study-buddy/secrets/openrouter-api-key` eksklusivt uten overskriving, med eierkontroll og avvisning av symbolske lenker. Appmappen og secrets-mappen har0700; nøkkelfilen har000 og er ikke koblet til backend. Ingen ekte nøkkel opprettet eller lest. Kun metadata kontrollert: tom ordinær fil, korrekt eier/rettigheter og plassering utenfor repoet. Ingen runtimeendringer, provider-/kontotilgang eller API-kall. Bare sesjonslogg/issues committes lokalt; ingen push.

En vanlig prosess kan ikke lese000-filen, men samme macOS-bruker kan endre rettighetene. Dette er ikke full isolasjon fra Codex eller andre prosesser med samme bruker. Filen ligger utenfor repo-/Docker-input og kan ikke inngå i dette repoets vanlige Git-commit. Manuell innlegging skal skje i egen Terminal med skjult inntasting, midlertidig200 og avsluttende000, aldri i chat eller som nøkkelliteral i kommandohistorikk. Senere eksplisitt backendtilkobling krever separat håndtering av lesetilgang og eksisterende live-/kost-/overføringsporter; filens eksistens aktiverer ingenting.

Brukeren valgte deretter en enklere `.env` i prosjektroten. Opprettet filen eksklusivt med eneste linje `OPENROUTER_API_KEY=` og rettighet0600, uten å lese eksisterende nøkkelinnhold eller andre nøkkelfiler. Dette navnet er nå klargjort for lokal konfigurasjon; eksisterende backend har fortsatt ingen miljøvariabel-/dotenv-loader og forventer eksplisitt credential-injeksjon. Metadata/Git-kontroll bestod: ordinær fil,0600, ignorert av eksisterende `.gitignore` og ikke sporet av Git. Ingen runtimeendring, API-kall eller push. Den tidligere eksterne filen er urørt og trengs ikke for innlegging i `.env`. Git-ignorering hindrer vanlig add/commit; den kan overstyres med eksplisitt force-add og er ingen OS-tilgangssperre.

Brukeren godkjente deretter bare backendtilkobling til `OPENROUTER_API_KEY` og tester uten API-kall, og utsatte eksplisitt T1/material-/kostgodkjenning. BMAD aktivert én gang; brukerens avgrensning erstattet det ukommitterte pilotutførelsesutkastet med [backendspesifikasjon](../../../_bmad-output/implementation-artifacts/spec-4-8-backend-dotenv-configuration.md). Lite reversibelt konfigurasjonsarbeid uten uavklarte valg/eksterne sideeffekter følger workflowets oneshot-løp, uten nytt godkjenningsstopp eller implementasjonsagent; ett obligatorisk kontekstfritt reviewlag.

Implementert backendfactory `service_from_env_file()` som leser bare valgt variabel fra eksplisitt privat fil og injiserer den i eksisterende adapter/disabled Service. CLI `--check-provider-config [ENV_FILE]` sjekker kun lokalt og avslutter uten server/API-kall. Standard saved-oppstart leser fortsatt ingen nøkkelfil. Rettighets-/eier-/ordinærfilkontroll, maksimalt64KiB, enkel UTF-8 dotenv-syntaks uten shell/interpolering/miljøfallback og faste feiltekster. Ingen nøkkelverdi i repr/log/CLI/frontend; ekte `.env` er aldri åpnet under arbeidet eller testene, kun metadata kontrollert. README og nøyaktig Docker-allowlist oppdatert med ny backendkode; hemmelige filer forblir utelatt.

Før review:116 berørte config/bootstrap/context-kontroller bestod; én lokal sockettest feilet på sandboxens bind-sperre. Kun den ble kjørt på nytt med lokal tillatelse og bestod. Fire reviewfunn er vurdert enkeltvis: rettet ASCII/C1-validering, lagt til eieravvisning og ekte modul-/subprosess-test med syntetisk nøkkel og nettverkssperre, og fullført notater/logg. Etter rettelsene bestod kun de32 berørte sluttkontrollene (provider-config + manifestkompletthet). Ingen nye utsatte funn. Leveranseaudit: alle64 input-hasher korrekte, `.env` ignorert/ikke sporet/0600 og utenfor Docker; ingen reell credential-/konto-/hovedbok-/T1-tilgang eller API-kall. Ingen bred testgjentakelse, imagebygg eller push. Dette er en egen autorisert konfigurasjonsleveranse; kanonisk Story4.8 er fortsatt ikke fullført.

### Åpne punkter
- Ekte nøkkel/autentisering er ikke validert, og vanlig appoppstart er fortsatt saved. Senere eksplisitt livekomposisjon krever alle eksisterende provider-/konto-/kontekst-/kost-/regnskapsporter samt separat T1-material-/API-/evidens-/kostgodkjenning. Brukeren har uttrykkelig utsatt piloten.
