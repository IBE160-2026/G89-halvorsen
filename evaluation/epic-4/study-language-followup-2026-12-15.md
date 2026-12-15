# Oppfølging av valgt studiespråk

Dato: 15. desember 2026. Manuelle observasjoner er rapportert av Camilla Therese Halvorsen. Oppfølgingen bruker eksisterende kode og egne lokale testdata; ingen nye KI-kall er utført.

## Nye manuelle observasjoner

| Test | Eierens observasjon |
| --- | --- |
| Demo uten --live | Starter og fungerer som forventet. |
| Live med --live | Starter riktig; Summary, Quiz og Flashcards genererer innhold. |
| T3.pdf | Stoppes av inputgrensen. Ny feilmelding fungerer og anbefaler kortere PDF. |
| T1-live-pilot.pdf — English, Detailed | Summary blander norsk og engelsk. Quiz-spørsmål og svaralternativer er på norsk. Flashcards er hovedsakelig engelske, men har norske formuleringer og faguttrykk. |
| T1-live-pilot.pdf — Norwegian Bokmål, Detailed | 9 viste Flashcards-kort i dette forsøket. Det ene kortet eieren kontrollerte, var på norsk. |

De ni viste kortene er et nytt resultat, separat fra tidligere åtte godkjente Flashcards08-kort og den tidligere rapporten om åtte viste kort. Antall viste kort dokumenterer ikke faglig/kildemessig kvalitet. Ingen kontroll av alle ni kort, råsvarets antall eller eventuelle kildeavvisninger er rapportert. Norsk tekst i originale kildesitater er forventet også når English velges; språkkravet gjelder det forfattede studiematerialet.

Dette er brukerobservasjoner, ikke en ny gjennomgang av lagrede modellresponser. Ingen forsøks-/filhash, konkret ny kostnad eller eksakt modellrespons er bundet til dem i denne oppfølgingen. Tidligere [manuelle funksjonsobservasjoner](manual-browser-live-2026-12-14.md) og agentkontroller av separate eldre resultater er ikke omskrevet til nye språk-/kvalitetsbevis.

## Bekreftede kodeforhold og mulig årsak

Kodeveien fører en/nb fra Study language via registreringen til den låste økten, preflight.build og resultatvalideringen. Det er ikke påvist at koden mister eller erstatter språkvalget på denne veien. Dette er en kode-/testkontroll, ikke en rekonstruksjon av det historiske nettleserforsøkets faktiske forespørsel.

Før endringen beskrev prompten valgt språk kort som «in study language en/nb», samtidig som den fremhevet originalspråklige kilder og uoversatte sitater. Den manglet en eksplisitt språkregel for hvert forfattet tekstfelt. Denne uklarheten kan bidra til at norsk kilde påvirker engelskvalgt studiemateriale; den er ikke bevist som eneste årsak til de rapporterte svarene.

Validatorene sammenligner kandidatens språkmetadata med valgt språk og kontrollerer struktur og kildeplassering. De fastslår ikke det faktiske språket i setningene. Et svar kan dermed ha language=en og gyldige kilder, men likevel inneholde norsk tekst. Metadata- eller kildetreff er ikke språk- eller faglig kvalitetsaksept.

## Forbedrede instruksjoner

Den felles systemprompten navngir nå English eller Norwegian Bokmål, og skiller uttrykkelig mellom forfattet innhold og originale sitater:

| Funksjon | Tekst som skal følge valgt studiespråk |
| --- | --- |
| Summary | Alle overskrifter, avsnitt og listepunkter: blocks[].content[].text og blocks[].items[].content[].text. |
| Quiz | questions[].question, hvert options[]-alternativ og explanation. |
| Flashcards | cards[].front og cards[].answer. |

Vanlige formuleringer og fagtermer skal oversettes naturlig til valgt språk, uten unødvendige tospråklige parentesforklaringer. Egennavn, etablerte forkortelser, formler og kode kan beholdes når det er riktig, med forklaring på valgt språk. references[].excerpt er det uttrykkelige unntaket: sitatet kopieres ordrett på originalspråket, med korrekt original physicalPage. Språkmetadata og JSON-nøkler/enumverdier skal fortsatt følge kontrakten. Modellen bes kontrollere både forfattet språk og ordrette sitater før ett endelig JSON-svar.

Bare systeminstruksjonene er endret i forespørselen. En lokal sammenligning mot forrige build-funksjon med identiske egne kilder bekrefter at kilde-/brukermeldingen, skjema, modell, leverandørvalg, tokenramme og priskrav er uendret. Ingen kilde oversettes, klippes eller normaliseres. Ingen automatisk nytt forsøk, ekstra modellkall eller språkgjenkjenningsheuristikk er innført.

De lengre instruksjonene gjør forespørselen større; den eksisterende input-/kostkontrollen beregner fortsatt hele den faktiske forespørselen. Ingen grense er økt. De tre provider-skjemaenes hash er uendret, mens komplette forespørselsbytes og tilhørende snapshot-hasher er endret med vilje. Eldre konkrete request-/forsøksbindinger gjelder sine historiske bytes og er ikke automatisk godkjenning av et nytt forsøk. Privat autoritet og kostnadsregister er ikke endret i dette arbeidet.

## Lokal verifikasjon

14 nye tester kontrollerer begge språk og alle funksjoner/nivåer: forståelig språkvalg, alle forfattede felt, kildeinstruksjoner behandlet som ubetrodde data, uendret kildepayload/sidetall og motsatt-språklige sitater som fortsatt godtas ordrett. Feil språkmetadata avvises fortsatt. Dette er tester av instruksjoner og validering med egne eksempeltekster, ikke modellgenerering eller bevis for faktisk språketterlevelse.

Kommando fra prosjektmappen:

```text
.venv/bin/python -m pytest -q backend/tests/test_language_instructions.py backend/tests/test_preflight.py backend/tests/test_preflight_sessions.py backend/tests/test_provider_schema.py backend/tests/test_generation.py backend/tests/test_live.py backend/tests/test_t1_pilot.py backend/tests/test_t1_practice_pilot.py backend/tests/test_summary_validation.py backend/tests/test_quiz_validation.py backend/tests/test_flashcard_validation.py --tb=short
```

Resultat: **768 bestått** (15,85 sekunder). Ytterligere **65 leveranse-/konteksttester og 57 subtester** bestod (1,27 sekunder); ett socket-avhengig tilfelle var utelatt. De fem tidligere komplette request-snapshotene måtte oppdateres for den tilsiktede promptendringen; provider-skjemaenes separate bindinger er beholdt. Kilde-/buildidentiteter er kontrollert; ingen frontend-/demoinnholds- eller skjemaendring er gjort.

## Status og videre verifikasjon

Instruksjonsforbedringen er implementert og lokalt testet. Den nye prompten er **ikke live-verifisert**, og tekstspråk blir fortsatt ikke bevist av backendvalideringen. Språkfeilen beholdes derfor som åpen for ny faktisk verifikasjon. Ingen full faglig/kildebasert kvalitetsevaluering eller ferdigstillelse av Story 4.8/4.9 er utledet.

Backend må startes på nytt for å ta i bruk nye instruksjoner; eksisterende generert materiale endres ikke. En senere avtalt live-kontroll bør skille English/Detailed med norsk PDF fra Norwegian Bokmål/Detailed og kontrollere hvert generert felt i Summary, Quiz og Flashcards, mens sitatene sammenlignes ordrett med originalen. Neste kontroll må registrere ny økt/forsøk, aktiv kode-/promptidentitet og faktisk requestidentitet privat der dette er tilgjengelig; manglende bindinger merkes uttrykkelig. Ekstra leverandørkall avtales separat.

Ny sesjonslogg: [manuelle live-tester og studiespråk](../../.logs/camilla-halvorsen/949-2026-12-15-12-35-36-manuelle-live-tester-og-studiesprak.md).

Kontrollert kodegrunnlag før endringen: `cd1e5c1a14e79d24de1531c33f3a85e42f9ddb56` (inkluderer oppstartsloggen, med samme gamle prompt).

- `backend/app/preflight.py`: SHA-256 `6027ada565f13da30aa0f5f66711804e9477250e628df8ee90ea4eb6b09d39de`.
- `backend/tests/test_language_instructions.py`: SHA-256 `57eabc7143c9e680ca26e9ca6b4d8597d04181a70600f64ee1d8f257b80199f5`.


### Avsluttet etter brukerens ønske

Ingen flere kodeendringer eller KI-kall gjøres i denne oppfølgingen. Endringene er lokalt testet, men **valgt språk er ennå ikke verifisert med ekte KI**. Review er ikke ferdigstilt: gjenstående presiseringer gjelder en sterkere språkmetadataassert, Summary-listeelementer, en oversatt-sitat-mutasjon og en varig reproduserbar sammenligning med gammel request-builder. Den utførte engangssammenligningen er ikke lagret som en selvstendig kommando i rapporten. Disse punktene og ny live-verifikasjon står åpne; ingen full kvalitetsaksept påstås.
