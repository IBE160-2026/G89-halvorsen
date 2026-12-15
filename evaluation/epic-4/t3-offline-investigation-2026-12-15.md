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

[Frontendens feilvisning](../../frontend/src/study/useStudySession.ts) samler `context-limit`, `cost-limit`, `setup-required` og `accounting` i samme melding. Meldingen alene skiller derfor ikke inputgrensen fra oppsett eller kostnadsforhold. Eksisterende private autoritetsmetadata passerte kontrollen under denne undersøkelsen, og registeret hadde ingen uavklarte hold og rom for en reservasjon innen testtaket. Dette er dagens kontrollpunkt, ikke bevis for tilstanden under det historiske nettleserforsøket.

Registerets innhold var uendret før og etter undersøkelsen. Ingen `.env` eller ekte nøkkel ble åpnet, ingen nøkkellaster eller live-adapter ble startet, og nettverk var eksplisitt sperret i diagnostikken. Det ble ikke gjort KI-/konto-/tokeniseringskall. Lokale kostnadsgrenser, autoritet og appkode er uendret.

Privat, Git-ignorert tallgrunnlag og reproduksjonsskript er lagret under `private/live-browser/t3-offline-investigation-2026-12-15.{json,py}` med filmodus 0600. Skriptet registrerer selv lokale PDF-hasher, kodeidentiteter, baseline-commit, egen skripthash, konfigurasjonens fingeravtrykk/revisjon og Python-/pypdf-versjoner i tallgrunnlaget ved hver kjøring. Dokumenttekst og komplette forespørsler er ikke lagret der; midlertidige PDF-kopier ble ryddet av den ordinære lokale flyten.

## Verifikasjon og videre arbeid

Eksisterende offline-tester for forhåndskontroll, pilotestimat, genereringsstopp og live-oppsett ble kjørt:

```text
.venv/bin/python -m pytest -q backend/tests/test_preflight.py backend/tests/test_t1_pilot.py backend/tests/test_generation.py backend/tests/test_live.py --tb=short
```

Resultat: **378 bestått**. Disse er regresjonstester med egne testdata og simulerte forhold; de erstatter ikke målingene av de lokale PDF-ene over eller en faglig kvalitetskontroll.

Videre arbeid er en tydeligere feilmelding og en separat vurdering av hvordan større dokumenter kan støttes med forsvarlig inputkontroll. Ingen grense er hevet, kilde er kuttet eller automatisk nytt forsøk lagt til. Full faglig/kildebasert evaluering og øvrige Story 4.8/4.9-krav gjenstår.
