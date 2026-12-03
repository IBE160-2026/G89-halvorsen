# AI Study Buddy — historie 1.2

## 2026-12-03 kl. 13:03 — Camilla Halvorsen

### Oppgave

Starte historie 1.2 etter Camillas uttrykkelige instruks, med prosjektets bmad-build-arbeidsflyt. Dette autoriserer planlegging av neste historie, men velger ikke automatisk en demo-PDF eller avslutter 1.1.

### Plan

- Lese AGENTS.md, sprintstatus og tidligere oppfølging; kjøre bmad-build-resolver én gang og følge genererte steg 1–2.
- Gjenbruke gyldig Epic 1-kontekst; undersøke eksisterende kontrakter, typeverktøy, tester og tillatelsesporten.
- Skrive [utviklingsspesifikasjon som draft](../../_bmad-output/implementation-artifacts/spec-1-2-prepare-permitted-source-checked-saved-summaries-for-the-demo.md) med konkrete filer, akseptanse og testmatrise; avklare PDF før plangodkjenning/implementering.
- Forrige historie: [1.1-loggen](984-2026-12-01-20-16-00-ai-study-buddy-historie-1-1.md).

### Resultat

- Resolverkjøringen lyktes. Gjeldende workflow har ingen ekstra prepend-/append-steg eller persistent facts. Steg 1 ble gjennomført med ren arbeidskopi på main og startrevisjon `955c0f60f05758d674e68c603988f027556c4503`. Cachekontroll viste at epic-1-context.md er gyldig og ikke eldre enn planfilene; konteksten ble gjenbrukt uten ny kompilering.
- Canonical Story 1.2 i epics.md og reviewkopien samsvarer om seks akseptanseblokker og PDF-porten. 1.1 har fungerende, låst bootstrap, men står fortsatt in-progress på grunn av registrerte Windows-/manuelle bevis. Brukerens startinstruks er ikke behandlet som fullføring av 1.1.
- Arbeidsflytens uttrykkelige delegering ble fulgt med én skrivebeskyttet undersøkelsesagent. Gjenbruk: HealthResponse, eksisterende bootstrap-tester og låser. Typekontrollen har hardkodet Health-projeksjon; 1.2 trenger faktisk backend-schema→TS-generering, strenge candidate/accepted-skjemaer og ren validator med NFC/whitespace og originaltekstsegmenter.
- Primær dokumentasjon for json-schema-to-typescript ble kontrollert som planlagt generator: https://github.com/bcherny/json-schema-to-typescript . Ingen ny pakke ble installert eller versjonslås endret. Verktøyet skal pinnes før konsumenter ved senere autorisert implementering.
- Draft bruker dispatch og full sprintnøkkel `1-2-prepare-permitted-source-checked-saved-summaries-for-the-dem`. Den inneholder ett samlet mål, filer/oppgaver ordnet etter avhengighet, sju matriserader og de seks kanoniske akseptanseblokkene som krav. Estimert verktøytelling er rundt 1600 tokens etter komprimering; ingen sekundær leveranse er skilt ut.
- Planen krever nøyaktig fire nb/en × brief/detailed-varianter, frosne originalbaserte dekningstilfeller før scoring, separat faktasjekk, uforandrede fysiske sidespor, helkandidat-avvisning ved én kildesvikt, ingen fallback/reparasjon, inert innhold og app-eide identiteter. Kun senere uttrykkelig godkjente filer får smal PDF-ignore-unntak; private bevis er utenfor Git/browser/logger.
- Ett menneskeeid åpent spørsmål står igjen: Camillas konkrete endelige PDF-valg/godkjenning, tillatte bruksområder og relevante evidensvilkår. Ingen godkjent fil eller tillatelsesprotokoll ble funnet. Story-/prototypegodkjenning, T1–T3 og syntetiske eksempler kan ikke fylle dette hullet.
- bmad-build steg 2 krever at Open Questions presenteres og at agenten «HALT for the human's answers». Checkpoint 1/plangodkjenning er ikke nådd fordi dette spørsmålet er åpent. Ingen 1.2-kode, PDF-lesing/uttrekk, endelige assets, modell-/provider-/token-/billing-/budsjettkall, kostnadsfil eller app-/modelltest er utført. Testkommandoene i draft er planlagt, ikke kjørt.
- `git diff --check` bestod. Sprintstatus er uendret: 1.1 in-progress, 1.2 backlog mens spesifikasjonen er draft. Eksisterende PDF-oppfølging i issues.md oppdateres uten duplikat. Bare denne loggen og issues.md committes lokalt; ingen push.

### Åpne punkter

- Camilla må velge og uttrykkelig godkjenne den konkrete endelige demo-PDF-en og dens tillatte lokal-/demo-/repo-/pakkeformål, med relevante ansvar-/tilgangs-/gjennomgangs-/slettevilkår, før noen 1.2-implementering eller endelige assets. Videreføres i eksisterende PDF-punkt i issues.md.
- Deretter avklare siste Open Questions og gjennomføre bmad-build Checkpoint 1 for spesifikasjonen før implementering. 1.1s Windows-/manuelle kontroller og senere særskilt API-/kostnadsautorisasjon står uendret i eksisterende prosjektoppfølging.
