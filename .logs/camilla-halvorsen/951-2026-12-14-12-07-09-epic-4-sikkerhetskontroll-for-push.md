# Epic 4 – sikkerhetskontroll før publisering

## 2026-12-14 kl. 12:07 — Camilla Halvorsen

Oppdatert 2026-12-14 kl. 16:20: avbrutt kostnadsopprydding og tilbakeføring etter uttrykkelig eiergodkjenning.

### Oppgave
Kontrollere upushede commits for nøkler og privat informasjon. Brukeren har senere avbrutt hele kostnads-/historikkoppryddingen og godkjent publisering av faktiske OpenRouter-API-kostnader. Denne eksisterende sesjonsloggen beholdes og oppdateres; ingen ny sesjonslogg opprettes.

### Plan
- Bevare resultatene fra sikkerhetskontrollen og alle tidligere prosjektcommits.
- Fjerne kun de to oppryddingscommittene, spesifikasjonen og de uttrykkelig godkjente ekstramappene/-filene.
- Bevare kode, tester, tidligere BMAD-dokumentasjon og private pilotbevis uendret; ingen nøkkellesing, API-kall eller push.

### Resultat
- Opprinnelig GitHub-baseline ble kontrollert skrivebeskyttet og stemte med lokal origin/main. De 38 prosjektcommittene omfattet 1218 forskjellige blobversjoner, inkludert mellomversjoner og senere slettet innhold.
- Ingen identifiserte ekte API-nøkler, private PDF-filer eller overlapp med godkjent privat T1-kildetekst/Summary ble funnet i de kontrollerte Git-versjonene. Tilordnings-/entropitreff ble avklart som allerede publiserte syntetiske testpassord og pakkeintegritetshasher. Kontrollens metode gir ingen absolutt garanti mot alle typer hemmeligheter.
- Fem nye bilder ble visuelt kontrollert som syntetisk testmateriale; eksisterende demopubliseringstillatelse ble kontrollert.
- Konto-/kostnadsopplysninger ble identifisert i historikken. Brukeren har uttrykkelig godkjent publisering av faktiske OpenRouter-API-kostnader og avbrutt den foreslåtte oppryddingen. Kostnadsopplysningene er ikke omskrevet. Dette gir ikke tillatelse til å publisere nøkler eller privat PDF-/generert T1-innhold, og er ikke en push-godkjenning.
- Etter godkjent oversikt ble `8c6916c78fb4cdeedc73093318863bb9d701fc4b` og `ae0dab0a8597984b3e23ff149030ff8267a21ae6` fjernet fra main-historikken. Main ble tilbakeført til `ac6365e18ba0fbe241898fdb37b87c98825df209` før denne eksisterende loggfilen og statuspunktet ble oppdatert. Alle 38 tidligere prosjektcommits er bevart med samme identifikatorer.
- Oppryddingsspesifikasjonen, `G89-halvorsen-clean-review`, `privacy-cleanup-private`, den ekstra ignorerte mappen `private/security-audit-2026-12-14` og de to midlertidige revisjonsfilene ble fjernet. Endringene i kontrollkode/tester i den separate kopien ble forkastet; de ble aldri overført til originalprosjektet.
- Private kostnadsregistre og kallmarkører ble kontrollert uendret før og etter slettingen. Eksisterende .env og fire private test-PDF-er er fortsatt Git-ignorert og ikke sporet; ingen nøkkelverdi eller .env-fil ble åpnet.
- Ingen nye sikkerhetskopier, API-kall eller push. Ingen produksjonskode eller tester endret; ingen gjentatte applikasjonstester. Verifisering skjer med Git-sammenligning mot `ac6365e18ba0fbe241898fdb37b87c98825df209`, bevarte commit-identifikatorer og kontroll av de presist avgrensede slettebanene.
- Det tidligere personvernpunktet om kostnadsopprydding er avsluttet etter eierbeslutning. Ufullførte live-/kvalitets-/leveransekrav i Story 4.8/4.9 er uendret og markeres ikke som bestått.

### Åpne punkter
Ingen nye fra denne avviklingen. Tidligere produkt-/testpunkter i `issues.md` består; denne kontrollen er ingen funksjonell sluttgodkjenning av Epic 4.

### Lokale prosjektcommits før eventuell push
Disse 38 tidligere upushede committene beholdes uendret. I tillegg kommer én lokal commit med denne oppdaterte sesjonsloggen og avsluttet statuspunkt; den kan ikke oppgi sin egen hash her.

| Commit | Innhold (opprinnelig commitmelding) |
|---|---|
| `50c54e542d6ce10d9ed3301285671233a3cc1055` | feat: add supervised bounded PDF extraction |
| `5046ab39184ba4f6401c873399ce247bac13d5e7` | feat: add registered bounded PDF upload |
| `4089402c24cba168c59834ffd77b3837ef02dfdc` | feat: add retained PDF source policy and guarded readiness |
| `a71ccbfff70703da42f61b5dccf0efe84e3813fa` | feat: preserve project spending and pending reservations |
| `a3dd320f736cfcf8b9de5734ca863f308574146c` | feat: prepare complete study requests with local eligibility gates |
| `9b4f79da4833d50f095cf997c789e75148138d31` | feat: implement bounded source-checked study generation |
| `b0da0fceab0183d0b04715a2ccf856de7297b669` | feat: connect own-PDF startup to the temporary study journey |
| `b6801e7e9feded841f3eb6efb1f653dee64464a4` | docs: prepare bounded Story 4.8 pilot and review protocol |
| `f6bd666abcd0fcc38f86f291c7f32f8f06287096` | Logg: openrouter lokal nøkkellagring |
| `eaffb0f023dd7cfcd1a7be1fdcdccc7a9bb60b0d` | Logg: klargjør lokal dotenv for OpenRouter |
| `451bae44767279427ed695fd41750f40d9e8c949` | Logg: Story 4.8 oppsettskontroll og pilotavklaringer |
| `64b223b0c7f10a1d85aeaf1169dd4f3539e39210` | feat: add explicit backend dotenv credential configuration |
| `cf59fcce0b63ec63e4d272db37d2e0bf9c3d3bcc` | docs: record local T1 pilot readiness and approval scope |
| `4a70fca7445c3c5452c707c6829f13982b63cca4` | docs: record authorised T1 inspection and account preflight |
| `6056a7adb84d5e00b9c22a8dfcdb3f64e5d6e91d` | docs: verify public pilot limits and remaining account actions |
| `acbe7fa7bce1dd103dcb2d8ab5879d1e958a8f04` | docs: close pilot owner confirmations and retain technical gate |
| `90503d5ea502e05fb8a287852a873bee88786e8b` | docs: recommend locally countable low-cost pilot model |
| `657c37a51079b3e3dd12191326fa7233929ca6ba` | chore(evaluation): verify conditional model token coverage |
| `917f824b19f9765405ed9c13376dbb2542bc0cc9` | docs(evaluation): prepare authorised estimated-token T1 pilot |
| `405860de365fa2c027cfd2bdad1806cab683bb27` | feat(evaluation): add bounded T1 pilot and record provider rejection |
| `3fad71abf9b134317bb10d22ab4cabac9b7b1116` | fix(preflight): project candidate schemas into native Vertex format |
| `bb5098681fc5f4674db4c1f9f8c471b9d9690b3f` | feat(evaluation): prepare blocked Story 4.9 report and checks |
| `8eb463b8a82cb37aca3898062378410f5eb011a0` | feat(delivery): prepare traceable local examiner handoff |
| `fd7e33f10729e3ce580cc4bba31628181bc230cd` | Logg: Epic 4 manuell gjennomgang |
| `b5edd71a512953d4b12a09ab7ce1cdb07d11f764` | fix(study): recover safely from manual PDF upload errors |
| `09f94074bb4ecfc7ffbfa0be7e412eacc4816ce3` | Logg: Epic 4 manuell PDF-reaksept |
| `0e5b44db85cc24446e8e4081949c8673905c2a62` | Logg: Story 4.8 lokal Summary-formatkontroll |
| `4d0b8d3b3c2269e7d69ebc3116f47a3cfa34a90c` | feat(evaluation): gate a single reconciled Summary retry |
| `b2c2183acfff3c1176bd3b7eb459f4c204edc5d1` | docs(evaluation): record approved Summary call03 rejection |
| `ffe8065aea7c38e59cc9f987b17bfdd906044a1a` | Logg: målrettet diagnose av Summary HTTP 400 |
| `12b41dd0063e00b329ab22cd473bf10b05cb530c` | fix(evaluation): simplify Summary provider array schema |
| `ec89104b0e2912afe4dd040dcbd3b353e03c67ba` | fix(evaluation): prepare final controlled Summary attempt |
| `cc55ff60ef1ed31c49fef4bd257b95ed602485e9` | docs(evaluation): record final Summary call and source rejection |
| `8bc00f496eb395deefd470ee7289b305a5a1b7d4` | fix(study): require verbatim contiguous Summary citations |
| `e6fd7c2f77f4468ef592517fc698ab4db425eaad` | fix(evaluation): prepare Summary05 under six-call limit |
| `76d482a60bc5dfbbae4ac1f8a92bdc2176acbfd9` | docs(evaluation): record accepted Summary05 and pending manual review |
| `5e70f86b98a724ceece04eee8707a3173899e391` | docs(evaluation): record Brief acceptance and prepare practice continuation |
| `ac6365e18ba0fbe241898fdb37b87c98825df209` | feat(evaluation): resume reviewed T1 practice attempts |

### Godkjent push — 2026-12-14 kl. 16:22

Brukeren ba uttrykkelig om push til GitHub etter gjennomgangen. Ren arbeidskopi, main, korrekt origin og fravær av sporet .env/private test-PDF-er ble kontrollert. `git push origin main` lyktes: GitHub main ble oppdatert fra `8e579c9db972411ea68cfad1e79384db493d1817` til `f918456e40ce926767d2635752016482d85d30f7` med de 39 gjennomgåtte lokale committene. De to avbrutte oppryddingscommittene inngår ikke i main-historikken. Denne loggoppdateringen committes og pushes som oppfølging. Ingen .env-/nøkkellesing, API-kall, nye sikkerhetskopier eller endret kravstatus. Ingen nye åpne punkter.


## 2026-12-15 kl. 10:05 — Camilla Halvorsen

### Oppgave
Kontroller at API-nøkler ikke følger med, og push lokale commits til GitHub etter uttrykkelig brukerbestilling.

### Plan
Hent siste origin-referanse. Kontroller filbaner, alle sporede filer i HEAD, mellomversjoner i de upushede commitene og commitmetadata uten å åpne .env eller vise potensielle nøkkelverdier. Push main normalt etter kontroll, og før resultatet i eksisterende sikkerhetslogg etter sesjonslogg-regelen.

### Resultat
Git fetch bekreftet at main var17 commits foran origin/main, uten divergens. Kontrollen omfattet1001 sporede filbaner,1026 unike blobversjoner og17 utgående commits. Mønstre for OpenRouter/OpenAI-/Google-/GitHub-/AWS-nøkler, private nøkler og nøkkel-/credential-tilordninger ga ingen uavklarte treff;4 eksplisitte test-/plassholdertreff ble unntatt. Ingen nøkkelverdi eller .env-innhold ble lest fra arbeidskopien eller vist/logget. Kontrollen er mønsterbasert og gir ingen absolutt garanti mot enhver type hemmelighet.

.env, privat live-autoritet og eksisterende kostnadsregister er Git-ignorert. Ingen .env med hemmeligheter, private live-/evalueringsmapper eller originale T1-/T2-/T3-/T1-live-pilot-PDF-er finnes blant de kontrollerte Git-objektenes filbaner. Tidligere godkjente faktiske kostnadstall i dokumentasjon er bevart.

`git push origin main` lyktes: GitHub main ble oppdatert fra998bc3f tilcc6f35fb023a1c7749acf241c82d533ceb734082 med de17 gjennomgåtte commitene. Lokal HEAD og origin/main stemte etter push, og arbeidskopien var ren. Denne sikkerhetsloggen committes og pushes som separat oppfølging. Ingen KI-/OpenRouter-kall, appkodeendringer, historikkomskriving eller force-push er utført.

### Åpne punkter
Ingen nye fra sikkerhetskontroll/push. Eksisterende T3-årsak og øvrige produkt-/kvalitets-/evalueringspunkter i issues.md består; publisering er ikke faglig sluttaksept.


### Ny kontroll av lokale commits før eventuell push — 15. desember 2026 kl. 12:09

**Oppgave:** Kontroller lokale commits for API-nøkler før push. Denne bestillingen er en kontroll, ikke en ny push-instruksjon.

**Plan:** Hent origin, kontroller alle sporede HEAD-filer og hver mellomversjon/filbane i de lokale commitene, samt commitmetadata. Les kun Git-objekter og ignore-regler; ikke åpne .env eller private filer. Vis bare antall og eventuelle maskerte treffmetadata. Før kontrollen her og kontroller den nye loggcommiten som tillegg.

**Resultat:** Git fetch bekreftet main4commits foran origin/main uten divergens, fra baselinec71ff2bebc1bd2ee7314ef8d90f7a29a9fbf5c73 til0302f7777ce0e480ccce7d77a4774cdb281f143c. De kontrollerte lokale commitene er0520ffa (T3-logg),0449d81 (T3-undersøkelse),e59bffb (feilveiledningslogg) og0302f77 (feilveiledning/tester/byggidentiteter).

Kontrollen omfattet1004sporede filbaner og1001unike blobversjoner, inkludert historiske mellomversjoner og alle4commitmetadata. Filbaner ble kontrollert for hver commit, også om samme blob kunne forekomme under flere navn. Ingen sporet .env med hemmeligheter, private mapper, originale test-PDF-er eller vanlige private nøkkelfiler ble funnet. Mønstre for OpenRouter/OpenAI/Google/GitHub/AWS-nøkler, private nøkkelblokker, credential-tilordninger og Bearer-litteraler ga0uavklarte treff;4eksplisitte syntetiske test-/plassholdertreff ble unntatt. Ingen mulige nøkkelverdier er skrevet ut eller logget. Gitleaks er ikke installert; kontrollen brukte et lokalt mønsterbasert Git-objektskript og er ingen absolutt garanti mot enhver type hemmelighet.

Ignore-kontroll bekrefter .env, private/live-browser/authority.json, privat T3-diagnostikk, test-data/pdfs/T3.pdf og frontend/dist/index.html som ignorert. Private arbeidsfiler ble ikke åpnet, faktisk nøkkel ble ikke lest og ingen KI-/kontokall utført. Arbeidskopien var ren. Ingen nøkler ble funnet som krevde fjerning; ingen appkode, konfigurasjon eller historikk er omskrevet. Denne loggoppdateringen committes lokalt og inngår i en siste tilleggskontroll. Ingen push er utført.

**Åpne punkter:** Ingen nye sikkerhetsfunn. Eksisterende produkt-/evalueringspunkter består uendret.


### Godkjent push av fem kontrollerte commits — 15. desember 2026

**Oppgave:** Push til GitHub etter uttrykkelig brukerbestilling og fullført nøkkelkontroll.

**Plan:** Kontroller ren main, riktig origin og ventende commits. Push normalt uten force; dokumenter observert resultat og push denne loggoppfølgingen separat.

**Resultat:** `git push origin main` lyktes. GitHub main ble oppdatert fra c71ff2bebc1bd2ee7314ef8d90f7a29a9fbf5c73 til 8776032482b8f73a40fffa14a8fa904af0e7f359 med de fem gjennomgåtte commitene. Disse omfatter T3-undersøkelsen, tydeligere feilveiledning og tilhørende logger/sikkerhetskontroll. Arbeidskopien var ren før push. Ingen .env/nøkkel/private PDF-er ble åpnet, ingen KI-kall eller kodeendring er gjort i denne push-økten. Denne loggen committes og pushes som oppfølging.

**Åpne punkter:** Ingen nye fra push; tidligere større-PDF-/kvalitets-/evalueringspunkter består.
