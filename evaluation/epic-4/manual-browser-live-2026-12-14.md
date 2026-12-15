# Manuelle live-tester i nettleseren

Registrert 14. desember 2026. Tester og rapportør: Camilla Therese Halvorsen.
Grunnlaget er eierens rapport om egne tester med ekte KI-generering i nettleseren,
ikke nye agentkjørte tester eller en ny kontroll av lagrede svar.

Nyere manuelle tester har avdekket språkblanding ved English/Detailed. Se [språkoppfølgingen 15. desember](study-language-followup-2026-12-15.md); tidligere vellykket generering er ikke full språk-/kvalitetsaksept.

## Rapporterte observasjoner

| PDF | Innstillinger | Rapportert resultat |
| --- | --- | --- |
| `T1-live-pilot.pdf` | Norwegian Bokmål (norsk bokmål), Detailed | Summary fungerte. Quiz fungerte med 10 spørsmål. Flashcards fungerte med 8 kort. |
| `T1.pdf` | English, Brief | Summary fungerte. Quiz fungerte med 10 spørsmål. Flashcards fungerte med 10 kort. |
| `T3.pdf` | English, Brief | Genereringen ble avvist med meldingen «Own-PDF generation is unavailable with the current setup or limits». Årsaken er ikke bekreftet. |

T1-live-pilot.pdf og T1.pdf føres som separate filtilfeller. Rapporten inneholder
ikke filhasher, eksakte forsøkstidspunkter, råsvar, transportlogger eller kostnader.
Ingen slik binding eller måling er utledet fra filnavnene eller fra at innhold ble vist.
For det rapporterte T3-nettleserforsøket er verken underliggende avvisningsårsak eller eventuell leverandørkontakt
fastslått. Den generelle meldingen dokumenterer ikke alene hvilken grense eller
oppsettskontroll som slo inn.

Innstillingene og antallene for T1-live-pilot.pdf er presisert av eieren etter den
første registreringen. De åtte Flashcards-kortene er et rapportert antall viste kort;
rapporten fastslår ikke om flere kort ble foreslått eller utelatt i dette forsøket.

## Oppfølging 15. desember: lokal undersøkelse av T3

En [frakoblet undersøkelse](t3-offline-investigation-2026-12-15.md) gjenskaper `context-limit` for prosjektets T3.pdf med English og Brief: PDF-behandlingen passerer, men det konservative inputestimatet overskrider den lokale grensen. Den lokale genereringsflyten stopper før reservasjon og transport. Dette er en sannsynlig forklaring på meldingen over; det historiske nettleserforsøket er fortsatt ikke bundet til en lagret forsøkskode eller filhash. Ingen nye KI-kall er gjort, og større dokumenter er ikke gjort kjørbare av denne undersøkelsen.

## Lokalt live-oppsett og testgrenser

Dette beskriver oppsettet klargjort 14. desember 2026, ikke nye kontroller av
konto, nøkkel, kostnader eller de rapporterte nettleserforsøkene.

- Live-modus er testet på macOS. Windows og vanlig Linux-kjøring er ikke verifisert; dagens live-oppstart har en macOS-sperre. Docker-demoen er fortsatt lagret og nøkkelfri.
- Egen OpenRouter-konfigurasjon kreves: backendens private `.env`, godkjent leverandørdokumentasjon og `private/live-browser/authority.json`, som peker på det eksisterende kostnadsregisteret. Dette private oppsettet følger ikke med en GitHub-nedlasting.
- Den lokale tillatelsen er gyldig i høyst sju dager fra klargjøringen 14. desember 2026. Endrede forutsetninger krever ny kontroll. `uv run --locked python -m backend.app.main --check-live` kontrollerer filmetadata, dokumentasjon og bokførte beløp uten å lese nøkkelen eller kontakte leverandøren. Den bekrefter ikke autentisering, leverandørtilgjengelighet eller ledig eierskap til registeret.
- Inntil USD 0,35 reserveres per forespørsel. Tidligere kostnader teller med i testtaket på USD 1,50 og prosjekttaket på USD 5. Ukjent kostnad eller opptatt register sperrer videre generering; registeret skal ikke slettes eller nullstilles. Ingen nye faktiske kostnadsbeløp er målt i denne rapporten.
- **Generate Summary**, **Generate Quiz** og **Generate Flashcards** sender dokumenttekst til OpenRouter og kan koste penger. Oppstart, opplasting, kildevisning og øving gjør ingen KI-kall. Ingen automatiske nye forsøk gjøres.
- Start med `uv run --locked python -m backend.app.main --live`, og åpne http://127.0.0.1:8000. Stopp en tidligere server med **Ctrl+C** først. På **Home** velges PDF, **Study language** og **Summary detail**, deretter bekreftes tillatelsen før **Generate Summary**. **Quiz → Generate Quiz** og **Flashcards → Generate Flashcards** starter de øvrige genereringene.

## Hva dette bekrefter, og hva som gjenstår

Dette er eierens manuelle observasjon av vellykket live-generering gjennom
nettleseren for de to oppgitte T1-filene, med de oppgitte innstillingene og antallene.
Det er et tillegg til de tidligere lokale testene med simulerte svar.

Vellykket generering er ikke fullstendig kvalitetssikring. Det er ikke rapportert
en full manuell kontroll av sammendragenes dekning, Quiz-spørsmål/fasit,
Flashcards-spørsmål/svar eller alle kildehenvisningenes plassering og faglige støtte
mot original-PDF-ene. Ingen slik kvalitetsaksept eller generell læringsgevinst markeres
som bestått. De tidligere agentkontrollene av [Quiz07](quiz07-quality-review.md) og
[Flashcards08](flashcards08-quality-review.md) gjelder sine egne lagrede resultater,
ikke automatisk disse nye nettlesergenereringene.

Videre oppfølging:

- T3 er nå lokalt avvist av inputestimatgrensen, som beskrevet i oppfølgingen over. Bevar skillet mellom denne reproduksjonen og den ubekreftede historiske forsøkskoden; vurder støtte for større dokumenter separat før ny generering.
- Kontroller kvalitet og kildehenvisninger mot originalene for de nye resultatene, og dokumenter faktisk omfang.
- Knytt eventuelle senere kostnads-/transportmålinger til riktige forsøk; denne rapporten fastsetter ingen nye beløp eller samlet kallantall.

Story 4.8 og 4.9 beholder status `review`. Full pilotaksept, protokollfrys og full
evalueringsmatrise er ikke ferdigstilt av disse observasjonene. Den lagrede demoen
er fortsatt standard og anbefalt testmetode for sensor uten API-nøkkel.
