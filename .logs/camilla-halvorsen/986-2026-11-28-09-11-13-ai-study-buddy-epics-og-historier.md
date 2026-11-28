# AI Study Buddy — epics og brukerhistorier

## 2026-11-28 kl. 09:54 — Camilla Halvorsen

### Oppgave

Gjennomføre `/bmad-create-epics-and-stories` fra ferdig PRD/UX/arkitektur. Brukeren har bekreftet dokumentutvalget («Bruk disse»), kravgrunnlaget («C»), fire epics (uttrykkelig godkjenning/C), og nå historie 1.1 («Jeg godkjenner»). Brukerføringen er at epic 3 er en nøkkelfri forhåndslagret demo, mens ekte PDF-behandling og KI kommer i epic 4. Alle 42 FR-er og sikkerhet/kildepålitelighet/UX skal ivaretas gjennom hele prosjektet.

### Plan

- Følge installert skill i sekvens, én historie om gangen i steg 3. Før hver historie inn under riktig epic etter brukerens godkjenning; avklar fullført epic før neste epic.
- Bevare godkjente kilder og krav, demo/live-skille og eier-/avhengighetsregler; utforme konkrete Given/When/Then-kriterier og kravsporbarhet.
- Kontrollere dekning, uendret godkjent innhold, lenker og korrekt workflowstatus; oppdatere prosjektoppfølging uten duplikater.

### Resultat

- Workflow-tilpasninger har ingen ekstra aktiveringssteg/fakta. Norsk samtale og engelske prosjektdokumenter følger dokumentert brukerpreferanse. Valgfri bmad-spec er ingen sperre; brukeren valgte direkte epics/stories.
- Godkjent hovedgrunnlag er PRD/addendum i `prds/prd-G89-halvorsen-2026-11-03/`, DESIGN/EXPERIENCE i `ux-designs/ux-G89-halvorsen-2026-11-14/` og final `architecture/architecture-G89-halvorsen-2026-11-26/ARCHITECTURE-SPINE.md`, alle under `_bmad-output/planning-artifacts/`. technology.md er bakgrunn tilpasset gjennom arkitekturen, ikke nye produktkrav.
- [epics.md](../../_bmad-output/planning-artifacts/epics.md) bevarer alle 42 aktive FR-er og fem NFR-er ordrett med opprinnelige ID-er. Pensjonerte FR-16/20/22/23 er utelatt uten omnummerering. Støtteinventaret har 31 AR-er, fire SR-er, ni EV-er og 25 UX-DR-er. Alle 42 FR-er har ett epic-hovedansvar (14/12/7/9), med fullt støttekart og felles sikkerhets-/kilde-/UX-regler gjennom hvert relevant inkrement.
- Godkjente epics er (1) nøkkelfri sammendrags-/kilde-/øktflyt og native/valgfri Docker-grunnlag, (2) Quiz, (3) Flashcards og komplett forhåndslagret tospråklig demo, (4) egne PDF-er/ekte KI med parser/prosess/ressurs/kostnad/personvern og full evaluering. Epics 1–3 krever ingen kjørende PDF-parser/provider/token/budsjettkall. Forberedte tillatte originalside-snapshots er demoressurser. FR-42s komplette lagrede demo tilhører epic 3; separat livevalidering tilhører epic 4. Bootstrap inngår først i epic 1, ikke som eget teknisk epic.
- Steg 1–2 er fullført; steg 3 er aktivt. `requirementsConfirmed: true`, `epicsConfirmed: true`, `approvedStories: ["1.1"]`, `currentEpic: 1`, `currentStory: "1.2"` og `currentStoryStatus: proposed-awaiting-user-review` gjenspeiler siste brukerføring. Steg 4 er ikke lastet; ingen senere historier er utformet.
- Brukerens godkjenning av 1.1 er ført inn under Epic 1 i epics.md, med samtlige seks akseptanseblokker bevart byte-for-byte. Historien gjelder lokal nøkkelfri Vite/FastAPI-oppstart, eide versjoner/låsefiler, same-origin/native health/Home, sikker credential-/datagrense, tilgjengelig grunnleggende shell og README/native smoke-bevis. [Story 1.1-reviewfila](../../_bmad-output/planning-artifacts/epics-drafts/story-1-1.md) er merket approved-for-planning og peker til det kanoniske dokumentet. Godkjent plan betyr ikke implementert/testet kode.
- Opprettet [story-1-2.md](../../_bmad-output/planning-artifacts/epics-drafts/story-1-2.md) til gjennomgang: «Prepare permitted, source-checked saved summaries for the demo». Den avhenger bare av 1.1 og har seks Given/When/Then-blokker: tillatt én demo-PDF, forberedt originalsidekart, fire nb/en × brief/detailed-sammendrag med faktakontroll/dekningsrubrikk, minimale rene backendkontrakter/avledede frontendtyper, streng lokal struktur-/kildeaksept og selvstendig lokal verifikasjon. Ugyldig én Summary-kilde avviser hele kandidaten; bare eksakt/NFC+blanktegn sidetreff tillates. Dekningspunkter fastsettes fra originalens lesbare native-tekst før review, uten å fjerne manglende forventninger. Ingen private T1–T3, livekall, automatisk reparasjon eller nytt UI/API-endepunkt forskutteres. Planen velger ingen faktisk demo-PDF og utfører ingen innholdsproduksjon.
- Historie 1.2 venter på review av korrekthet, omfang og testbare kriterier før innføring. Appens senere leseflyt kan gjenbruke de samme akseptansesjekkene; lagrede data får ingen permanent trusted-content-bypass. Full story-nivådekning av FR/NFR/UX mv. er fortsatt under arbeid, ikke påstått fullført.
- Dokumentkontroll består: ordrett FR/NFR-kildelikhet, 42 unike FR-epic-tilordninger, nøyaktig én kanonisk godkjent 1.1 med uendrede kriterier, seks komplette kriterieblokker og bare tidligere avhengighet i 1.2, kilde-/reviewlenker og konsistent status. `git diff --check` består. Ingen app-/plattform-/modelltester, implementering, installasjoner, bygg, servere eller eksterne API-kall er utført i planleggingen.
- Eksisterende arkitektur-/implementeringspunkt i issues.md er oppdatert til godkjent 1.1 og review av 1.2. Ingen dupliserte oppfølgingspunkter. Bare denne loggen og issues.md committes lokalt; produktdokumentene er skrevet i arbeidskopien, ingen push.

### Åpne punkter

- Review/godkjenning av historie 1.2 og deretter videre sekvensiell story-utforming/godkjenning samt endelig story-nivådekning for alle 42 FR-er og støttekategoriene gjenstår; videreført i eksisterende arkitektur-/implementeringspunkt i issues.md. Eksisterende demo-/materialtillatelser, kontrakt-, plattform-, sikkerhets- og evalueringsoppfølging består. Ingen implementering eller livebruk er autorisert av historiegodkjenningen.
