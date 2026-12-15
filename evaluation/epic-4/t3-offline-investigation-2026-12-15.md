# T3-avvisning: lokal undersøkelse

Dato: 15. desember 2026. Grunnlag: eierens [manuelle nettlesertest](manual-browser-live-2026-12-14.md), faktisk kode og eksisterende lokale test-PDF-er. Kodegrunnlag: `c71ff2bebc1bd2ee7314ef8d90f7a29a9fbf5c73`.

## Funn

Avvisningen er gjenskapt lokalt for prosjektets T3.pdf med English og Brief. PDF-behandlingen når `source-ready`, men hele Summary-forespørselen overskrider grensen for dagens konservative inputestimat. Backend returnerer `context-limit` før kostnadsreservasjon og transport. Den oppgitte meldingen i nettleseren brukes også for denne koden.

Dette er en bekreftet årsak i den lokale reproduksjonen og en sannsynlig forklaring på eierens observasjon. Det historiske nettleserforsøket mangler lagret forsøkskode, filhash og eksakt tidspunkt i den manuelle rapporten. Derfor kan reproduksjonen ikke alene bevise hvilken kontroll som slo inn i akkurat det forsøket.

## Sammenligning gjennom faktisk kode

Den ordinære registreringen, opplastingen, isolerte PDF-worker og kildepolicyen ble brukt med generering deaktivert. Målingene er kjørt med Python 3.14.7 og pypdf 7.3.1. Deretter ble komplette forespørsler bygget i minnet med `preflight.build` og kontrollert med `estimated_count` og `check`. Ingen dokumenttekst eller forespørselskropp ble sendt til KI-tjenesten eller lagret i rapporten.

| Lokal PDF | Innstillinger | Sider | Beholdte tegn | Summary-kropp, UTF-8-byte | Konservativt inputestimat | Resultat av lokal forhåndskontroll |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| T1-live-pilot.pdf | Norwegian Bokmål, Detailed | 6 | 9 878 | 16 371 | 196 504 | `eligible` |
| T1.pdf | English, Brief | 10 | 5 993 | 12 371 | 164 504 | `eligible` |
| T3.pdf | English, Brief | 40 | 74 990 | 88 590 | 774 256 | `context-limit` |

`eligible` betyr at den lokale forhåndskontrollen passerer. Det er ikke et nytt vellykket KI-forsøk eller bevis på faglig kvalitet. T3 er 7 483 125 byte, under opplastingsgrensen på 10 MiB; 40 sider er under 50-sidersgrensen, og 74 990 beholdte tegn er under genereringsgrensen på 100 000. De registrerte varslene om grafisk materiale hindret ikke `source-ready`; de er ikke bevis for at grafisk innhold er forstått.

Alle tre funksjonenes T3-forespørsler ble kontrollert separat i minnet:

| Funksjon | Forespørselsbyte | Konservativt inputestimat | Lokal kontroll |
| --- | ---: | ---: | --- |
| Summary | 88 590 | 774 256 | `context-limit` |
| Quiz | 87 044 | 761 888 | `context-limit` |
| Flashcards | 86 741 | 759 464 | `context-limit` |

Dette er diagnostikk av forespørslene; det viser ikke at Quiz eller Flashcards ble forsøkt i eierens avviste T3-økt.

## Hvilken grense slår inn?

I [preflight.py](../../backend/app/preflight.py) brukes følgende godkjente pilotestimat for hele den serialiserte forespørselen, inkludert instruksjoner, skjema, sidemarkører og tekst:

```text
inputestimat = 8 × antall forespørselsbyte + 65 536
lokal grense for inputestimat = 250 000
```

Dette gir høyst 23 058 byte for hele forespørselen etter denne kontrollen; 23 059 byte gir et estimat på 250 008 og avvises. Denne inputestimatkontrollen begrenser hele forespørselens byte, ikke bare dokumenttekst, og kommer i tillegg til den separate grensen på 50 PDF-sider. JSON-escaping, språk og skjema bidrar også til størrelsen.

774 256 er et estimat, ikke et målt tokenantall eller en bevist tokenizergrense. Konfigurasjonens modellkontekst er 1 048 576, og outputtaket er 8 192. Her er det den separate lokale 250 000-grensen som stopper. Undersøkelsen beviser ikke at T3 overskrider modellens faktiske kontekstvindu, eller at modellen ville godtatt forespørselen hvis lokalgrensen ble endret. Brief endrer ønsket sammendragsdetalj, men forkorter ikke det beholdte kildematerialet i forespørselen.

## Genereringsflyt, andre mulige årsaker og kostnader

T3 ble også kjørt gjennom `SessionStore.start_generation` og den ordinære genereringsoppgaven, med en eksplisitt sperret transport og en budsjettstub som ville stoppet ved ethvert reservasjonsforsøk. Resultatet var `rejected/context-limit`, **0 reservasjonsforsøk og 0 transportforsøk**. Forberedt kilde ble bevart som `source-ready`. Dette bekrefter den lokale stopp-rekkefølgen uten en ekte transport eller kostnadsreservasjon.

På undersøkelsens kodegrunnlag samlet [frontendens feilvisning](../../frontend/src/study/useStudySession.ts) `context-limit`, `cost-limit`, `setup-required` og `accounting` i samme melding. Den opprinnelige meldingen alene skilte derfor ikke inputgrensen fra oppsett eller kostnadsforhold. Eksisterende private autoritetsmetadata passerte kontrollen under denne undersøkelsen, og registeret hadde ingen uavklarte hold og rom for en reservasjon innen testtaket. Dette er dagens kontrollpunkt, ikke bevis for tilstanden under det historiske nettleserforsøket.

Registerets innhold var uendret før og etter undersøkelsen. Ingen `.env` eller ekte nøkkel ble åpnet, ingen nøkkellaster eller live-adapter ble startet, og nettverk var eksplisitt sperret i diagnostikken. Det ble ikke gjort KI-/konto-/tokeniseringskall. Lokale kostnadsgrenser, autoritet og appkode er uendret.

Privat, Git-ignorert tallgrunnlag og reproduksjonsskript er lagret under `private/live-browser/t3-offline-investigation-2026-12-15.{json,py}` med filmodus 0600. Skriptet registrerer selv lokale PDF-hasher, kodeidentiteter, baseline-commit, egen skripthash, konfigurasjonens fingeravtrykk/revisjon og Python-/pypdf-versjoner i tallgrunnlaget ved hver kjøring. Dokumenttekst og komplette forespørsler er ikke lagret der; midlertidige PDF-kopier ble ryddet av den ordinære lokale flyten.

## Oppfølging: tydeligere veiledning og større PDF-er

Feilvisningen er nå endret slik at eksisterende `context-limit`, `cost-limit`, `accounting` og `setup-required` gir ulike meldinger. Ved input-/kontekstavvisning vises «The study request could not be accepted within the current input limits. Use New session to try a shorter PDF. Available study material is preserved.» Dette beskriver den lokale kontrollen uten å fastslå et målt tokenantall eller en avvisning hos leverandøren. Automatisk nytt forsøk er fortsatt sperret, og tidligere studiemateriale beholdes. Dagens API bruker også `setup-required` for en vedvarende regnskapssperre; oppsettmeldingen nevner derfor uverifisert kostnadssporing i tillegg til tjenestekonfigurasjon. Ingen API-koder er lagt til.

For større dokumenter er en mulig separat løsning å beholde hele kilden og ett kall per funksjon, men vurdere en egen inputpolicy for nettlesermodusen. Dagens modellkontekst minus 8 192 output gir et mulig tak på 1 040 384 for samme konservative inputestimat. T3 Summary gir totalt 782 448 når output er med, så den lokale beregningen ville passe under dette taket. Den eksisterende kostnadsberegningen bruker allerede hele modellkonteksten som grunnlag; under de samme pris- og regnskapsforutsetningene er beregnet maksimum USD 0,3350528 fortsatt innen USD 0,35 per forespørsel.

Dette er et forslag, ikke en innført eller leverandørverifisert utvidelse. Det krever en egen versjonert inputpolicy med ny bevisbinding, grense-/stopp-/tidskontroll og lokal verifikasjon, samtidig som den historiske pilotpolicyen og kostnadsregistrene bevares. Ny live-verifikasjon må avtales separat. Å kutte kilden skjult eller automatisk dele opp i flere betalte kall er ikke del av forslaget. T3 avvises fortsatt av dagens 250 000-grense.

## Verifikasjon og videre arbeid

Eksisterende offline-tester for forhåndskontroll, pilotestimat, genereringsstopp og live-oppsett ble kjørt:

```text
.venv/bin/python -m pytest -q backend/tests/test_preflight.py backend/tests/test_t1_pilot.py backend/tests/test_generation.py backend/tests/test_live.py --tb=short
```

Resultat: **378 bestått**. Disse er regresjonstester med egne testdata og simulerte forhold; de erstatter ikke målingene av de lokale PDF-ene over eller en faglig kvalitetskontroll.

Den tydeligere veiledningen er implementert. Videre arbeid er den separate vurderingen av støtte for større dokumenter med forsvarlig inputkontroll. Ingen grense er hevet, kilde er kuttet eller automatisk nytt forsøk lagt til. Full faglig/kildebasert evaluering og øvrige Story 4.8/4.9-krav gjenstår.


## Verifikasjon av ny feilveiledning — 15. desember 2026

Bygging og lint med `npm --prefix frontend run build` og `npm --prefix frontend run lint` bestod. Nettleserkontrollen brukte Chromium mot `backend.tests.own_pdf_server` på 127.0.0.1:8029, med en egen midlertidig root og sperret utgående trafikk. Dette er egne PDF-fixtures og simulerte forhåndskontroller/svar, ikke en ny live-test med T3 eller en kvalitetsaksept.

Fra `frontend/` ble følgende kjørt mot denne testserveren:

```sh
PLAYWRIGHT_EXTERNAL_SERVER=1 PLAYWRIGHT_OWN_PDF_FIXTURE=1 PLAYWRIGHT_BASE_URL=http://127.0.0.1:8029 npx --no-install playwright test --max-failures=1 --grep 'distinct guidance|context rejection permits|setup guidance|terminal Summary setup|blocked accounting stays|confirmed Quiz answer survives|Flashcard position and content survive'
```

**21 nettlesertilfeller bestod** (25,4 sekunder): 19 nye tilfeller og to berørte tidligere tester. Dekningen omfatter lovlig umiddelbar `setup-required`, alle fire avvisningskategorier etter innvilget forsøk, ti sekunder uten automatisk gjentakelse for hver funksjon, kilder/Summary som beholdes, et bekreftet Quiz-svar, kortposisjon på kort 2 av 2 og manuelt bekreftet ny økt. Ved normal navigasjon skjules Flashcards-svaret igjen; testen kontrollerer at riktig kort og innhold fortsatt finnes, uten ny generering. Ved regnskapssperre bevares kostnadsveiledningen også etter et annet funksjonsforsøk og en ny økt.

Den endelige backend-kjøringen fra prosjektmappen var:

```text
.venv/bin/python -m pytest -q backend/tests/test_preflight.py backend/tests/test_generation.py backend/tests/test_generation_sessions.py backend/tests/test_live.py backend/tests/test_delivery_records.py backend/tests/test_container_context.py -k 'not test_container_outbound_guard_isolated_before_app_import' --tb=short
```

**308 bestått, 57 subtester bestått, ett tilfelle utelatt** (2,08 sekunder). Det utelatte tilfellet krever loopback-sockets som sandkassen blokkerer; ingen full backend-/Docker-verifikasjon påstås. Kilde-/manifest-/buildidentiteter og `git diff --check` passerer. Den tidligere dokumenterte HTML-ankerfeilen i full leveransesjekk er ikke rettet av denne endringen.

Kontrollerte filidentiteter for den nye veiledningen:

- `frontend/src/study/useStudySession.ts`: SHA-256 `55671230cb06effd61cb09d2d952a64b66e79a068df123dac910ff0b9903b207`.
- `frontend/dist/assets/index-DORmeTAV.js`: SHA-256 `cefd472fde882d4b60778634162ae18055582ded8be7068eac84dc10de2674ce`.
- `frontend/dist/index.html`: SHA-256 `ae52447c8b31c7404d49c3e9ed248ea26a4854564068254c02fa59483f17e8f9`.
