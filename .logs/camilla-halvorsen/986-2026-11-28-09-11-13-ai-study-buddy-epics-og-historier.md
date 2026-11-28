# AI Study Buddy — epics og brukerhistorier

## 2026-11-28 kl. 09:28 — Camilla Halvorsen

### Oppgave

Starte `/bmad-create-epics-and-stories` på brukerens uttrykkelige kommando, direkte etter ferdigstilt arkitektur. Brukeren bekreftet dokumentutvalget med «Bruk disse», og deretter kravgrunnlaget med «C» for å starte epic-design.

### Plan

- Følge installert skill i sekvens: validere kilder og krav i steg 1, deretter utforme epic-forslag i steg 2 etter brukerens C. Ingen senere steg lastes før neste brukerbekreftelse.
- Lese hele godkjente PRD/addendum, DESIGN/EXPERIENCE og ARCHITECTURE-SPINE; trekke ut krav til workflowens epics.md-mal uten å utforme epics eller historier ennå.
- Kontrollere kravdekning, kildeordlyd, ID-er, lenker og ventestatus. Gruppere etter selvstendige brukerutfall, vurdere felles filer/avhengigheter, og legge frem epic-forslaget for brukerens vurdering før historier.

### Resultat

- Ingen ekstra aktiveringssteg/vedvarende fakta. Konfigurasjon og dokumentert språkpreferanse er kontrollert: norsk samtale, engelske prosjektdokumenter. Valgfri bmad-spec er ikke en sperre; brukerens direkte valg av epics/stories gjelder.
- Brukeren bekreftet fem hovedkilder under `_bmad-output/planning-artifacts/`: PRD og addendum i `prds/prd-G89-halvorsen-2026-11-03/`, begge UX-kontrakter i `ux-designs/ux-G89-halvorsen-2026-11-14/`, samt final `architecture/architecture-G89-halvorsen-2026-11-26/ARCHITECTURE-SPINE.md`. technology.md er bakgrunn tilpasset gjennom arkitekturen, ikke nye produktkrav.
- Opprettet [epics.md](../../_bmad-output/planning-artifacts/epics.md) fra skillens mal: alle 42 aktive FR-er og fem NFR-er er bevart ordrett med opprinnelige ID-er. Pensjonerte FR-16/20/22/23 er utelatt uten omnummerering. I tillegg er 31 arkitekturpunkter, fire felles akseptanseregler, ni evaluerings-/leveransepunkter og 25 konkrete UX-krav trukket ut med kildesporbarhet.
- Inventaret bevarer AD-1–AD-17, starter/pinne-/kontraktseierskap, native macOS/Windows og valgfri Docker, nøkkelfri demo, manuell retry, tekst-/kilde-/økt-/oppryddings-/prosessgrenser, US$5/8192 uten reset og full PRD-kvalitetsmatrise. Foreløpige kandidater og fremtidige tester er ikke fremstilt som verifiserte.
- Brukerens C bekrefter kravgrunnlaget. Dokumentet har nå `requirementsConfirmed: true`, `stepsCompleted: [step-01-validate-prerequisites]`, `workflowStep: step-02-design-epics`, `epicDesign: proposed-awaiting-user-review` og `epicsConfirmed: false`. Fire foreslåtte epics er lagret med brukerutfall, FR-hovedansvar, avhengigheter, implementerings-/UX-rammer og dokumentasjons-/verifikasjonsporter. Steg 2 avventer godkjenning; steg 3 er ikke lastet, og individuelle historier/akseptansekriterier er ikke utformet.
- Forslagets rekkefølge er (1) nøkkelfri sammendrags-/kilde-/øktflyt med runnable native/valgfri Docker-grunnlag, (2) Quiz med feedback/kilder/resultat/restart, (3) Flashcards og komplett tospråklig demo, (4) egne PDF-er/reell generering med parser/prosess/ressurs/kostnad/personvern og full kvalitetsevaluering. Alle er v1; hvert inkrement skal virke uten senere epics. FR-42 fullføres for lagret demo i epic 3; reell KI-integrasjon vurderes separat i epic 4. Teknisk bootstrap inngår først i epic 1, ikke i et eget teknisk epic.
- Dekningskartet gir 14/12/7/9 primære FR-er per epic, til sammen alle 42 uten duplikater. Eget støttekart dekker samtlige NFR/AR/SR/EV/UX-ID-er. Felles sikkerhet/tilgjengelighet/kilde-/øktregler gjelder hvert inkrement, med reell parser/live-utvidelse i epic 4. Filoverlapp er vurdert: opplasting/status/tillatelser/parser/live beholdes samlet; Quiz/kort har egne brukerutfall og gjenbruker én validator/kontrakt/controller. Ingen ny produktmodus eller ny stakk er innført.
- Dokumentkontroll består: kilde-/uttrekkslikhet for samtlige FR/NFR-er, unike fortløpende AR/SR/EV/UX-ID-er, alle 42 FR-er kartlagt én gang og samstemt med epic-listene, samtlige støttekategorier dekket, eksisterende kildefiler/lenker og korrekt godkjenningsstatus. Første kontrollforsøk hadde en for grådig regex i selve kontrollen; den ble rettet, og kontrollen består uten dokumentendring. `git diff --check` består. Ingen app-/modelltester, implementering, installasjoner, bygg, servere eller eksterne API-kall er utført.
- Eksisterende arkitektur-/implementeringspunkt i issues.md er oppdatert fra kravgjennomgang til fire foreslåtte epics med full dekning, i påvente av brukerens godkjenning før story-utforming. Bare denne loggen og issues.md committes lokalt; produktdokumentet er skrevet i arbeidskopien, ingen push.

### Åpne punkter

- Brukerens vurdering/godkjenning av de fire foreslåtte epicene og deretter brukerhistorier med akseptansekriterier gjenstår; videreført i eksisterende arkitektur-/implementeringspunkt i issues.md. Eksisterende demo-, kontrakt-, plattform-, sikkerhets- og evalueringsoppfølging består; ingen dupliserte punkter er lagt til.
