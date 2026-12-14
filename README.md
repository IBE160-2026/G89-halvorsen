# G89 - AI Study Buddy (Camilla)

Gruppeprosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng).

Repoet inneholder gruppens applikasjon og dokumentasjon av utvikling, testing og kvalitetssikring med KI.

## Medlemmer

- Camilla Therese Halvorsen

## AI Study Buddy

AI Study Buddy er en KI-basert studieassistent utviklet for å hjelpe studenter med å bearbeide og repetere fagstoff fra PDF-dokumenter, som forelesningsslides og pensummateriale. Målet er å gjøre omfattende studiemateriale mer oversiktlig, forståelig og enklere å øve på.

Applikasjonen er utviklet for å tilby tre hovedfunksjoner:

- **Summary:** Genererer korte (*Brief*) eller detaljerte (*Detailed*) sammendrag på norsk bokmål eller engelsk.
- **Flashcards:** Gjør sentrale begreper og temaer om til digitale øvingskort.
- **Quiz:** Tester studentens forståelse gjennom flervalgsoppgaver med tilbakemeldinger.

En sentral del av løsningen er **kildesporbarhet**, der studenten kan undersøke originale tekstutdrag fra PDF-en gjennom funksjonen *View source*.

**Nåværende status:** Applikasjonen kan testes med en forhåndslagret demo uten API-nøkkel. Ekte KI-generering fra egne PDF-er er implementert, men ikke ferdig verifisert.

**Sensor anbefales å bruke den lagrede demoen.** PDF og studiemateriale følger med. Ingen konto, betaling eller `.env` er nødvendig, og demoen sender ikke dokumenttekst til en ekstern KI-tjeneste.

## Installasjon og oppstart

### 1. Installer verktøyene

Du trenger en nettleser og følgende versjoner:

| Verktøy | Versjon | Installasjon                                                                                                                                 |
| -------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Node.js  | 26.8.2  | [Last ned fra versjonsarkivet](https://nodejs.org/download/release/v26.8.2/): `.pkg` for macOS eller `.msi` for Windows. npm følger med. |
| npm      | 11.19.1 | Ved annen versjon: kjør `npm install --global npm@11.19.1`.                                                                               |
| uv       | 0.12.15 | Kjør kommandoen for ditt operativsystem nedenfor.                                                                                           |
| Python   | 3.14.7  | Installeres med uv i steg 3; separat Python-installasjon er ikke nødvendig.                                                                 |

Installer uv i **Terminal** på macOS:

```sh
curl -LsSf https://astral.sh/uv/0.12.15/install.sh | sh
```

Eller i **PowerShell** på Windows:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/0.12.15/install.ps1 | iex"
```

Se [uv sin installasjonsveiledning](https://docs.astral.sh/uv/getting-started/installation/) ved behov. Åpne terminalen på nytt etter installasjon, og kontroller versjonene:

```text
node --version
npm --version
uv --version
```

De skal vise `v26.8.2`, `11.19.1` og `uv 0.12.15`. Første installasjon krever internett. Docker og en kodeeditor er ikke nødvendig. Oppsettet er kontrollert på macOS; Windows er ikke verifisert.

### 2. Åpne prosjektmappen

Last ned prosjektet fra GitHub med **Code → Download ZIP**, og pakk det ut, eller bruk en eksisterende kopi. Åpne terminalen i mappen med `README.md`, `pyproject.toml`, `backend` og `frontend` – normalt `G89-halvorsen` eller `G89-halvorsen-main`.

```text
cd "sti til den utpakkede prosjektmappen"
```

Erstatt stien med plasseringen på din maskin. **Alle kommandoene nedenfor kjøres fra denne mappen**, ikke fra `frontend` eller `backend`. Bruk `ls` på macOS eller `dir` i PowerShell for å kontrollere innholdet.

### 3. Installer pakker og bygg appen

Kjør én kommando om gangen, og vent til hver er ferdig uten feil. Kommandoene er like på macOS og i PowerShell:

```text
uv python install 3.14.7
uv sync --locked
npm --prefix frontend ci
npm --prefix frontend run build
```

<a id="locked-setup-and-native-demonstration"></a>

### 4. Start appen

```text
uv run --locked python -m backend.app.main
```

La terminalen stå åpen, og åpne **[http://127.0.0.1:8000](http://127.0.0.1:8000)** i nettleseren. Denne ene serveren er tilstrekkelig. Stopp med **Ctrl+C**; startkommandoen over brukes også neste gang.

**Ved oppstartsproblemer:** Kontroller mappe og verktøyversjoner. Ved `Frontend build missing`, gjenta byggingen i steg 3. Er port 8000 opptatt, stopp din tidligere demo eller bruk `uv run --locked python -m backend.app.main --port 8001` og åpne **http://127.0.0.1:8001**. Hvis **Check session** vises, kontroller at serveren kjører og klikk knappen. Er økten utløpt, start på nytt fra **Home**.

## Slik bruker du AI Study Buddy

1. **Home:** Velg **Strategisk ledelse - demoutgave 2.pdf** under **Demo PDF**, deretter **Study language** og **Summary detail**. Prøv **Norwegian Bokmål** og **Brief** først. Kryss av i bekreftelsesboksen, og klikk **Generate Summary**. Knappen henter lagret innhold i denne demoen. **Use my own PDF** viser bare en forklaring om demoens begrensning.
2. **Summary:** Les sammendraget. **View source** åpner **Source excerpts** med filnavn, **Physical page** (PDF-sider telt fra 1) og originalspråklige utdrag. Lukk med **Close** eller **Escape**. Utdraget viser plasseringen; du vurderer selv om det støtter forklaringen.
3. **Quiz:** Velg **Go to Quiz** eller **Quiz**, og klikk **Load saved Quiz**. Velg et svar og klikk **Confirm answer** for tilbakemelding. Fortsett med **Next question**, og avslutt med **See results**. **Review all answers** viser svarene; **Restart same Quiz** starter samme sett på nytt.
4. **Flashcards:** Velg **Flashcards**, og klikk **Load saved Flashcards**. Tenk gjennom svaret før **Reveal answer**, og bla med **Next card** / **Previous card**. Avslutt med **Finish cards**, eller øv igjen med **Restart the same cards**.

Du kan bytte mellom funksjonene uten å miste fremdriften. **Home → Continue studying** tar deg tilbake til sist besøkte studievisning. For et annet språk eller detaljnivå, bruk **New session → Start new session**; **Cancel** beholder økten. Oppdatering eller lukking av fanen mister økten og fremdriften.

![Home i den lagrede demoen](docs/images/demo-home.png)

*Home med demo-PDF, Norwegian Bokmål og Brief valgt. Bildet er tatt fra den faktiske lagrede demoen i et bredere nettleservindu, uten beskjæring eller forvrengning.*

## Valgfri live-modus for egne PDF-er

Den lagrede demoen er fortsatt standard og anbefales for sensor. **På eierens klargjorte macOS-maskin** kan du starte en egen live-modus fra prosjektmappen etter installasjonen over:

```text
uv run --locked python -m backend.app.main --check-live
uv run --locked python -m backend.app.main --live
```

Åpne **http://127.0.0.1:8000**. Stopp en tidligere server med **Ctrl+C** først. **Home** skal nå vise **Own PDF · Temporary study session**. Velg PDF, **Study language** og **Summary detail**, bekreft tillatelsen til å bruke dokumentet, og klikk **Generate Summary**. Velg deretter **Quiz → Generate Quiz** og **Flashcards → Generate Flashcards**. **View source** og øving fungerer som i demoen.

**Generate** sender dokumenttekst til OpenRouter og kan koste penger. Oppstart, opplasting, kildevisning og øving gjør ingen KI-kall. Modusen bruker det eksisterende kostnadsregisteret: inntil USD 0,35 reserveres per forespørsel, tidligere kostnader teller med i testgrensen på USD 1,50 og prosjektgrensen på USD 5. Ingen automatiske nye forsøk gjøres. Ukjent kostnad eller opptatt register sperrer videre generering; ikke slett eller nullstill registeret.

Live-oppsettet er privat og følger ikke med ved nedlasting fra GitHub. Det krever backendens private `.env`, godkjent leverandørdokumentasjon og `private/live-browser/authority.json`, som peker på det eksisterende registeret. Den lokale tillatelsen er gyldig i sju dager fra klargjøringen 14. desember 2026; endrede forutsetninger krever ny kontroll. `--check-live` sjekker filmetadata, dokumentasjon og bokførte beløp uten å lese nøkkelen eller kontakte leverandøren. Den bekrefter ikke autentisering eller at ingen annen prosess eier registeret. Live-modusen er kun for lokal, ordinær oppstart på macOS; Docker-demoen er uendret.

Koblingen er kontrollert med lokale tester og simulerte svar. Ingen nye betalte kall er gjort for å verifisere nettleserens live-modus; full kvalitets- og funksjonsaksept gjenstår. Start igjen uten `--live` for å bruke den nøkkelfrie demoen.

## Prosjektstatus

Statusen nedenfor bygger på dokumentene og [sprintoversikten](_bmad-output/implementation-artifacts/sprint-status.yaml). Ferdig planlegging betyr ikke at alle funksjoner eller akseptansekrav er ferdig verifisert.

Enkelte leveranse- og evalueringsdokumenter beskriver status ved tidligere kontrolltidspunkter. [Story 4.8-loggen](.logs/camilla-halvorsen/956-2026-12-11-14-31-21-ai-study-buddy-historie-4-8.md) viser siste dokumenterte teststatus for live-piloten.

| Fase                                    | Status                                                                                            | Dokumentasjon                                                                                                                                                                                                                                                                                                       |
| --------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Idé og forarbeid                       | Avsluttet og videreført i PRD; Product Brief er `final`.                                       | [Product Brief](_bmad-output/planning-artifacts/briefs/brief-G89-halvorsen-2026-09-26/product-brief.md)                                                                                                                                                                                                              |
| Krav                                    | PRD er ferdigstilt som planverk (`final`).                                                      | [PRD](_bmad-output/planning-artifacts/prds/prd-G89-halvorsen-2026-11-03/prd.md)                                                                                                                                                                                                                                      |
| UX og arkitektur                        | Ferdigstilt som planverk (`final`).                                                             | [Design](_bmad-output/planning-artifacts/ux-designs/ux-G89-halvorsen-2026-11-14/DESIGN.md), [brukerflyt](_bmad-output/planning-artifacts/ux-designs/ux-G89-halvorsen-2026-11-14/EXPERIENCE.md), [arkitektur](_bmad-output/planning-artifacts/architecture/architecture-G89-halvorsen-2026-11-26/ARCHITECTURE-SPINE.md) |
| Plan for implementering                 | Fire Epics og 22 Stories planlagt; godkjent for ordnet utvikling med dokumenterte forutsetninger. | [Epics og Stories](_bmad-output/planning-artifacts/epics.md), [planleggingskontroll](_bmad-output/planning-artifacts/implementation-readiness.md)                                                                                                                                                                     |
| Lagret Summary, kilder og økt (Epic 1) | Implementert, men Epic 1 er fortsatt `in-progress` med åpne kontrollpunkter.                   | [Epic 1-gjennomgang](_bmad-output/implementation-artifacts/epic-1-review-2026-12-04.md)                                                                                                                                                                                                                              |
| Lagret Quiz og Flashcards (Epic 2–3)   | `done` etter funksjonsaksept; øvrige dokumenterte kontrollgap består.                         | [Epic 2-aksept](_bmad-output/implementation-artifacts/epic-2-acceptance-2026-12-06.md), [Epic 3-aksept](_bmad-output/implementation-artifacts/epic-3-acceptance-2026-12-08.md)                                                                                                                                        |
| Egne PDF-er og ekte KI (Epic 4)         | `in-progress`; Stories står i `review`. Live-pilot og full evaluering er ufullført.         | [Story 4.8-logg](.logs/camilla-halvorsen/956-2026-12-11-14-31-21-ai-study-buddy-historie-4-8.md), [evalueringsplan](evaluation/epic-4/full-evaluation.md)                                                                                                                                                             |
| Samlet leveranse og evaluering          | Lokal dokumentasjon er utarbeidet; full verifisering og samlet sluttaksept er ufullført.         | [Leveransedokumentasjon](delivery/README.md), [verifikasjon og mangler](delivery/verification.md)                                                                                                                                                                                                                     |

## Planlegging og prosess

Prosjektet bruker **BMAD** til å strukturere arbeidet fra krav og UX til arkitektur, Stories, implementering og review. Dokumentene skiller mellom planlagte krav, lokale kontroller, lagret demo og faktisk KI-evaluering.

- [BMAD-oppsett og arbeidsflyter](_bmad/) og [installerte BMAD-kommandoer](_bmad/_config/bmad-help.csv).
- [Planleggingsdokumenter](_bmad-output/planning-artifacts/) samler forarbeid, krav og design. [Epics og Stories](_bmad-output/planning-artifacts/epics.md) er den samlede planen; [Story-utkast](_bmad-output/planning-artifacts/epics-drafts/) er planleggingskopier.
- [Implementasjonsdokumenter](_bmad-output/implementation-artifacts/) inneholder spesifikasjoner og kontrollrapporter. [Utviklingslogger](.logs/camilla-halvorsen/) beskriver oppgave, fremgangsmåte, resultat og åpne punkter; [issues.md](.logs/camilla-halvorsen/issues.md) samler oppfølgingen.
- [Refleksjonsgrunnlag](delivery/reflection.md) dokumenterer KI-assistert utvikling og skiller faktisk evidens fra uverifiserte påstander.

## Mappestruktur

Forenklet oversikt over prosjektets sentrale mapper og filer. Lokale installasjoner, midlertidige filer og privat materiale er utelatt.

```text
G89-halvorsen/
├── README.md                # Oppstart, bruk og prosjektoversikt
├── frontend/                # React og TypeScript: grensesnitt og nettlesertester
│   ├── src/
│   └── tests/
├── backend/                 # Python og FastAPI: lokal tjeneste og tester
│   ├── app/
│   └── tests/
├── demo/                    # Godkjent PDF, lagret studiemateriale og review
├── docs/images/             # Skjermbilder
├── scripts/                 # Oppstarts-, kontroll- og Docker-hjelpeskript
├── deployment/              # Konfigurasjon og filoversikt for containerbygg
├── evaluation/epic-4/       # Planer, operatørskript og ufullført KI-evaluering
├── delivery/                # Kravoversikt, verifikasjon og refleksjonsgrunnlag
├── _bmad/                   # BMAD-rammeverk og konfigurasjon
├── _bmad-output/             # Planlegging og implementasjonsdokumenter
├── .agents/skills/          # Instruksjoner for agentarbeid
├── .logs/                   # Utviklingslogger og åpne punkter
├── pyproject.toml           # Python-avhengigheter og versjonskrav
├── uv.lock                  # Låste Python-pakker
├── Dockerfile               # Valgfri containerleveranse
└── compose.yaml             # Valgfri lokal Docker-oppstart
```

<a id="pilot-and-original-source-review-handoff-story-48"></a>
<a id="full-evaluation-preparation-story-49"></a>

## Kjente begrensninger og videre utvikling

- **Plattform:** Appen er kun testet på macOS som vertsoperativsystem. Det finnes også avgrensede Linux-containerkontroller kjørt på Mac; dette dokumenterer ikke vanlig kjøring på Windows eller Linux. Videre arbeid omfatter plattform- og tilgjengelighetskontroller, blant annet skjermleser og faktiske enheter.
- **Ekte KI fra egne PDF-er:** Kode for PDF-behandling og KI-forespørsler er implementert, men full flyt og kvalitet er ikke ferdig verifisert. Et Brief-Summary er manuelt akseptert med merknader. Etter skjemarettelsen ga det kontrollerte Quiz07-forsøket HTTP 200, og backend godtok alle ti spørsmål. En [agentkontroll mot PDF-en](evaluation/epic-4/quiz07-quality-review.md) bekrefter alle ti fasiter og kildeplasseringer, men tre forklaringer trenger presisering før full kvalitetsaksept. Eierens faglige godkjenning gjenstår. Ett kontrollert Flashcards-forsøk ga HTTP 200; åtte av ti kort ble godtatt, mens to ble utelatt av kildekontrollen. En [agentkontroll mot PDF-en](evaluation/epic-4/flashcards08-quality-review.md) bekrefter spørsmål, svar og kildestøtte for alle åtte viste kort, med ett valgfritt språklig forbedringspunkt. Dette er ikke fullført pilot eller eierens faglige godkjenning. De åtte tidligere godkjente evalueringskallene er brukt opp. Den separate live-modusen over gjelder nye, brukerutløste forespørsler innenfor de samme samlede kostnadsgrensene; se [Story 4.8-loggen](.logs/camilla-halvorsen/956-2026-12-11-14-31-21-ai-study-buddy-historie-4-8.md).
- **Evaluering:** Full evaluering av kvalitet, kildestøtte og tidsbruk er ufullført. Verken tidsbesparelse, læringsgevinst eller full PDF-dekning er dokumentert. [Evalueringsplanen](evaluation/epic-4/full-evaluation.md) beskriver gjenstående arbeid.
- **Midlertidige økter:** Materiale og fremdrift gjenopprettes ikke etter oppdatering, lukking eller utløpt økt. Språk og Summary detail er låst per økt; Quiz og Flashcards har ett lagret sett per språk.

<details>
<summary>Valgfritt: lagret demo med Docker på macOS</summary>

Krever startet Docker Desktop på macOS med Apple Silicon, samt uv og Python over. Fra prosjektmappen, med port 8000 ledig:

```text
uv run --locked python scripts/docker_demo.py verify-context
uv run --locked python scripts/docker_demo.py build
uv run --locked python scripts/docker_demo.py up
```

Åpne **http://127.0.0.1:8000**. Stopp med `uv run --locked python scripts/docker_demo.py down`. Første bygg krever internett. Docker er ikke testet på nytt ved denne README-oppdateringen.

</details>
