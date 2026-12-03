# AI Study Buddy — historie 1.2

## 2026-12-03 kl. 13:16 — Camilla Halvorsen

### Oppgave

Starte historie 1.2 etter Camillas uttrykkelige instruks, med prosjektets bmad-build-arbeidsflyt. Dette autoriserer planlegging av neste historie, men velger ikke automatisk en demo-PDF eller avslutter 1.1. Deretter ba Camilla om en avgrenset vurdering av T2 som foreløpig kandidat: norsk/engelsk, Brief/Detailed, kilder og deling til GitHub/sensor. Endelig PDF-valg skal godkjennes før implementering; T1/T3 beholdes som testdokumenter.

### Plan

- Lese AGENTS.md, sprintstatus og tidligere oppfølging; kjøre bmad-build-resolver én gang og følge genererte steg 1–2.
- Gjenbruke gyldig Epic 1-kontekst; undersøke eksisterende kontrakter, typeverktøy, tester og tillatelsesporten.
- Skrive [utviklingsspesifikasjon som draft](../../_bmad-output/implementation-artifacts/spec-1-2-prepare-permitted-source-checked-saved-summaries-for-the-demo.md) med konkrete filer, akseptanse og testmatrise; avklare PDF før plangodkjenning/implementering.
- Bruke PDF-skillen for lokal tekst-/visuell kandidatkontroll, undersøke offentlige primærkilder om delingsrammer og skrive innholdsfri kandidatrapport. Ikke lage endelige demoassets eller implementere historien.
- Forrige historie: [1.1-loggen](984-2026-12-01-20-16-00-ai-study-buddy-historie-1-1.md).

### Resultat

- Resolverkjøringen lyktes. Gjeldende workflow har ingen ekstra prepend-/append-steg eller persistent facts. Steg 1 ble gjennomført med ren arbeidskopi på main og startrevisjon `955c0f60f05758d674e68c603988f027556c4503`. Cachekontroll viste at epic-1-context.md er gyldig og ikke eldre enn planfilene; konteksten ble gjenbrukt uten ny kompilering.
- Canonical Story 1.2 i epics.md og reviewkopien samsvarer om seks akseptanseblokker og PDF-porten. 1.1 har fungerende, låst bootstrap, men står fortsatt in-progress på grunn av registrerte Windows-/manuelle bevis. Brukerens startinstruks er ikke behandlet som fullføring av 1.1.
- Arbeidsflytens uttrykkelige delegering ble fulgt med én skrivebeskyttet undersøkelsesagent. Gjenbruk: HealthResponse, eksisterende bootstrap-tester og låser. Typekontrollen har hardkodet Health-projeksjon; 1.2 trenger faktisk backend-schema→TS-generering, strenge candidate/accepted-skjemaer og ren validator med NFC/whitespace og originaltekstsegmenter.
- Primær dokumentasjon for json-schema-to-typescript ble kontrollert som planlagt generator: https://github.com/bcherny/json-schema-to-typescript . Ingen ny pakke ble installert eller versjonslås endret. Verktøyet skal pinnes før konsumenter ved senere autorisert implementering.
- Draft bruker dispatch og full sprintnøkkel `1-2-prepare-permitted-source-checked-saved-summaries-for-the-dem`. Den inneholder ett samlet mål, filer/oppgaver ordnet etter avhengighet, sju matriserader og de seks kanoniske akseptanseblokkene som krav. Estimert verktøytelling er rundt 1600 tokens etter komprimering; ingen sekundær leveranse er skilt ut.
- Planen krever nøyaktig fire nb/en × brief/detailed-varianter, frosne originalbaserte dekningstilfeller før scoring, separat faktasjekk, uforandrede fysiske sidespor, helkandidat-avvisning ved én kildesvikt, ingen fallback/reparasjon, inert innhold og app-eide identiteter. Kun senere uttrykkelig godkjente filer får smal PDF-ignore-unntak; private bevis er utenfor Git/browser/logger.
- Ett menneskeeid åpent spørsmål står igjen: Camillas konkrete endelige PDF-valg/godkjenning, tillatte bruksområder og relevante evidensvilkår. Ingen godkjent fil eller tillatelsesprotokoll ble funnet. Story-/prototypegodkjenning, T1–T3 og syntetiske eksempler kan ikke fylle dette hullet.
- bmad-build steg 2 krever at Open Questions presenteres og at agenten «HALT for the human's answers». Checkpoint 1/plangodkjenning er ikke nådd fordi dette spørsmålet er åpent. På dette planleggingstidspunktet ble ingen 1.2-kode, PDF-lesing/uttrekk, endelige assets, modell-/provider-/token-/billing-/budsjettkall, kostnadsfil eller app-/modelltest er utført. Testkommandoene i draft er planlagt, ikke kjørt.
- `git diff --check` bestod. Sprintstatus er uendret: 1.1 in-progress, 1.2 backlog mens spesifikasjonen er draft. Eksisterende PDF-oppfølging i issues.md oppdateres uten duplikat. Bare denne loggen og issues.md committes lokalt; ingen push.


#### Foreløpig vurdering av T2 etter ny brukerføring

- [Kandidatrapport](../../_bmad-output/implementation-artifacts/t2-candidate-assessment-2026-12-03.md) dokumenterer teknisk egnethet, avgrensninger, metode og uavklarte tillatelser. Draftspesifikasjonens åpne spørsmål peker nå til rapporten; ingen godkjenning eller implementering er utledet av kandidatvalget.
- T2: 24 fysiske sider, 1 215 340 byte, SHA-256 `c7f568a234b9adcb2241c1c13fbf92bc0c803311ba08635d192efecc546edd29`. Alle sider har tekst; pypdf fant 39 322 tegn / ca. 5 567 ord, pdfplumber 38 384 tegn, ingen erstatningstegn. Alle sider ble lest som tekst og visuelt oversett i kontaktark; side 1, 4, 5, 10–13, 15, 19, 21, 23 og 24 ble inspisert større.
- Brukte pypdf 7.1.1, pdfplumber 0.11.11 og PDFium 5.15.2 lokalt via separat midlertidig uv-miljø. Kun offentlige verktøypakker ble lastet ned; ingen prosjektavhengigheter/låser ble endret, ingen separat modell-/provider-API eller kostnadsfil ble brukt. Dokumentet ble ikke publisert på offentlig nettsted.
- Norsk strategifaglig tekst gir nok stoff til fire mulige varianter og minst fem kjerne-/ti detaljpunkter. Dette er egnethetsvurdering, ikke frossen fasit, fire ferdige sammendrag eller bestått kvalitetsaksept. Engelsk krever tospråklig kontroll, og kildeutdrag skal beholde originalspråket.
- 11 bildeobjekter på side 10–13, 15, 19 og 21 mister faginnhold i native tekst; tabeller på 4–5 krever originalkontroll. Side 24 er kort fortsettelse, ikke tomt sidespor. pypdf ga ti feilpekervarsler, men begge lesere og rendering lyktes; dette beviser verken full dekning eller ubrukelig dokument. Mulige faglige feil/typoer i notatene må vurderes separat fra lokalisering.
- Ett unikt tekstanker per side: eksakt treff 24/24, NFC/whitespace 24/24, avvist på andre sider 552/552. Kun utforskende lokalisering, ikke produksjonsvalidator, segmentbevis eller semantisk kildeaksept. Trykte sidetall samsvarer med fysisk nummerering; de står først i uttrekket, så en opprinnelig footer-rekkefølgetest var ikke relevant.
- Ingen åpenbare private kontakt-/studentopplysninger, hemmeligheter eller fortrolige saker funnet. Ingen e-post-/fødselsnummerkandidater; ett telefonmønstertreff var et historisk årstallintervall. Ingen vedlegg, felt, annotasjoner eller kryptering. Dette er avgrenset kontroll, ikke garanti.
- Hovedhindring for deling: opphav/lisens ikke dokumentert; notatene inneholder sitater og tredjepartsfigurer. Kontrollerte Kopinors veiledning og UHR/Kopinor-mønsteravtale 2025–2029 (lenket i rapporten). Intern undervisningsbruk gir ikke automatisk offentlig publiserings-/oversettelses-/KI-rett; faktisk avtalegrunnlag er ikke etablert. Sensorlevering vurderes separat med institusjonen. Verken full PDF, uttrekk eller avledede assets er klarert for GitHub.
- T1/T2/T3 ble rehashet uendret; T1 `6052cbb24d022f3e32845c6459303b1e1841890161ec87b76f23f1d4b8169474`, T3 `8c52a5e53bf633858718f20e0c535a358918ab200941ba72d3b3ac5880071cc8`. Alle er fortsatt Git-ignorert. Råuttrekk og rendringer ble kun opprettet i en separat privat midlertidig mappe og fjernet etter vurderingen; rapport/logg inneholder ingen slike utdrag eller bilder.
- Ingen applikasjonskode, endelige demoassets eller sprintstatus endret. 1.1 forblir in-progress, 1.2 backlog og spesifikasjonen draft. Kandidatkontroll er ikke start av implementering. Ingen apptester kjørt siden ingen kode ble endret. Kun logg og issues committes lokalt; ingen push.

### Åpne punkter

- T2 er kun foreløpig kandidat. Avklar forfatter/opphav, rettigheter til tekst/sitater/figurer og ulike lokal-/GitHub-/pakke-/sensor-/KI-formål før endelig valg. Camilla må velge og uttrykkelig godkjenne den konkrete endelige demo-PDF-en og dens tillatte lokal-/demo-/repo-/pakkeformål, med relevante ansvar-/tilgangs-/gjennomgangs-/slettevilkår, før noen 1.2-implementering eller endelige assets. Videreføres i eksisterende PDF-punkt i issues.md.
- Deretter avklare siste Open Questions og gjennomføre bmad-build Checkpoint 1 for spesifikasjonen før implementering. 1.1s Windows-/manuelle kontroller og senere særskilt API-/kostnadsautorisasjon står uendret i eksisterende prosjektoppfølging.
