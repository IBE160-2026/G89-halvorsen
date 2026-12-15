# Manuelle live-tester og valgt studiespråk

## 2026-12-15 kl. 12:35 — Camilla Halvorsen

### Oppgave
Start en egen sesjonslogg for eierens siste manuelle tester av AI Study Buddy, og undersøk hvorfor valgt studiespråk ikke følges konsekvent. Forbedre eventuelt instruksjonene for Summary, Quiz og Flashcards; generert studiemateriale skal bruke valgt språk mens originale kildesitater beholdes ordrett.

### Plan
- Registrer brukerens egne observasjoner separat fra tidligere pilotforsøk, uten å utlede full kvalitetsaksept.
- Følg valgt språk fra grensesnitt via registrering/økt til modellforespørsel og kandidat-/kildevalidering. Undersøk prompten og eksisterende tester før endring.
- Gjør en avgrenset rettelse og lokale regresjonstester der det er grunnlag. Ingen .env-/nøkkellesing, nye KI-/kontokall, kostnads-/inputgrenseendring eller push.

### Resultat
Eierens rapporterte observasjoner, registrert ved oppstart av denne oppfølgingen:

| Test | Observasjon |
| --- | --- |
| Demo-modus | Starter og fungerer som forventet uten --live. |
| Live-modus | Starter riktig med --live; Summary, Quiz og Flashcards genererer innhold. Dette er funksjonsobservasjoner, ikke full kvalitetsaksept. |
| T3.pdf | Genereringen stoppes av inputgrensen. Ny feilmelding fungerer og anbefaler kortere PDF. |
| T1-live-pilot.pdf — English, Detailed | Summary blander norsk og engelsk. Quiz-spørsmål og svaralternativer er på norsk selv om English er valgt. Flashcards er hovedsakelig engelske, med norske formuleringer og faguttrykk. |
| T1-live-pilot.pdf — Norwegian Bokmål, Detailed | 9 viste Flashcards-kort i dette forsøket. Ett kort ble kontrollert og var på norsk. Ingen kontroll av alle ni kort eller deres kilder er rapportert. |

De ni viste kortene tilhører et nytt separat forsøk. Tidligere Flashcards08 med åtte godkjente kort og senere rapportert test med åtte viste kort beholdes som egne historiske resultater. Ni viste kort er ikke ni faglig/kildebasert godkjente kort. Råsvaret og eventuelle utelatelser i det nye forsøket er ikke kontrollert.

Den viktigste rapporterte feilen er manglende etterlevelse av valgt studiespråk, særlig English med norsk kilde-PDF. Norsk tekst i originale kildesitater er forventet og skal ikke oversettes. Observasjonene gjelder generert studiemateriale; denne loggen inneholder ikke originale PDF-utdrag, råsvar, nye kostnadsbeløp eller verifiserte forsøks-/filhashbindinger.

Tidlig kodefunn: prompten omtaler valgt språk som en kort kode (en/nb), mens den også fremhever originalspråklige kilder. Validatorene sjekker språkmetadata og kildeplassering, men fastslår ikke tekstens faktiske språk. Dette er kodeforhold som kan bidra; eksakt årsak i det rapporterte modellsvaret er foreløpig ikke bevist.

### Åpne punkter
- Undersøk og forbedre språkkravet per generert felt; dokumenter lokale tester og behov for ny separat live-verifikasjon.
- Full faglig/kildebasert evaluering og alle øvrige plattform-/prosjektgap består.
