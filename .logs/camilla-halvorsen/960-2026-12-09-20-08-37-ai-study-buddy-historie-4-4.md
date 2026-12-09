# AI Study Buddy – historie 4.4

## 2026-12-09 kl. 20:28 — Camilla Halvorsen

### Oppgave
Implementere godkjent `/bmad-build` for Story 4.4 med eksisterende krav/kode/tester. Én lokal commit med sesjonslogg, ingen push, reell hovedbok eller leverandørkall. Samlet manuell Epic 4-gjennomgang etter implementeringen.

### Plan
- Gjenbrukte gyldig Epic 4-cache og [godkjent spesifikasjon](../../_bmad-output/implementation-artifacts/spec-4-4-preserve-project-spending-and-pending-reservations-across-restarts.md); BMAD rendret én gang.
- Én obligatorisk implementeringsagent, tre påkrevde reviewlag og målrettede rettelser/tester; ingen ny produktplanlegging.
- Verifiserte numerisk varighet, feil/krasj, ingen-hovedbok-demo og isolert lokal Mac-/containerlagring; konsoliderte logg/evidens.

### Resultat
Implementert foreldreid, beløpsbasert hovedbokmodul med eksakte heltalls nanodollar, oppavrunding, strengt versjonert skjema og US$5/conditional US$0,35-grenser uten automatisk reset/økning. Varig reservasjon skjer før tillatelse; faktiske kostnader og uavklarte beløp overlever øktendringer/omstart. Oppgjør er uavhengig av studieutfall; gamle/dupliserte/mismatchede callbacks håndteres uten studie-/leverandøridentiteter i lagring. Avstemming krever verifisert numerisk grunnlag og kan ikke redusere kjent forbruk. Standard demooppstart importerer/åpner ikke modulen.

En eid test beviste at Mac-flock ikke blokkerer Linux-containerflock på samme bind-mappe. Atomisk tom eierskapsmappe sikrer nå felles eksklusjon; krasj krever eksplisitt operatørverifisert stopp av alle eiere før gjenoppretting. Filoperasjoner er forankret til åpnet mappe, med kontrollert inode/bytes og ny eierskapskontroll før tillatelse. Rettet også pending-avstemmingskrasj som kunne miste høyere kostnader, hengende symlenker, fork-opprydding, valutapresisjon og levetid for ferdige capabilities.

Obligatorisk trelags review fullført; alle 12 funn har egne vurderinger og er rettet, ingen nye utsatte funn. Siste konsoliderte kontroll: **92 bestått, ingen utelatt, 0,71 sek** (91 numerikk/lagring + eksklusjon). Tidligere 312 berørte oppstart-/demo-/Quiz-/kort-/økt-/kontekstkontroller bestod; eneste sandboxblokkerte lokale listenerkontroll ble kjørt separat med nødvendig tilgang og bestod. Uendrede tester gjenbrukes; ingen bred UI-regresjon.

Siste kontrollerte 61-filers Docker-bygg med hash-/sidecareksklusjon bestod; imaget ble oppdatert etter reviewrettelsene. Endelig eid numerisk mount-probe bestod på målt Darwin/arm64 og kontrollert Linux/arm64: ukontendert eierskap, gjensidig Mac/container-blokkering, SIGKILL, bevart krasjmarkør/beløp, eksplisitt gjenoppretting, containerbytte og duplikatoppgjør. Kun midlertidig numerisk mappe montert, nettverk av og UID10001; fixtures/testcontainere fjernet. [Datert evidens](../../_bmad-output/implementation-artifacts/story-4-4-verification-2026-12-09.md) har kommandoer, endelig image og begrensninger.

Spesifikasjon done, sprint review. Checkpoint `82822623242aa6947e75763e78d23d64b1012483` innarbeides med amend til én lokal Story-commit over `4089402c24cba168c59834ffd77b3837ef02dfdc`; én-commit-kravet går foran separat loggcommit. Ingen reell prosjektkostnadsmappe/-fil, konto-/nøkkel-/limitoppsett, nye PDF-uttrekk, KI-/leverandørkall, kjøp eller push.

### Åpne punkter
- Windows-støtte for denne modulen er eksplisitt blokkert/ikke implementert og uverifisert; Mac/container beviser ikke Windows-lås/filsystem.
- Faktisk leverandør-/kontobevis, troverdig usage, lifetime-limit, komplette forespørsels-/kontekst-/kostgrenser og overførings-/forbruksmyndighet følger senere Epic 4-historier; numeriske tester gir ingen slik autorisasjon.
- Samlet manuell Epic 4-gjennomgang etter implementeringen.
