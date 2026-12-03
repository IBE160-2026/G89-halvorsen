# T2-basert demoutgave 1 - til Camillas gjennomgang

Dato: 2026-12-03. Status: **laget og teknisk kontrollert; ikke godkjent for distribusjon eller som endelig Story 1.2-datasett**.

Camilla godkjente at en separat PDF kunne bearbeides fra hennes egne T2-notater, uten slidefigurer/-tabeller og med vurdering av direkte sitater. Dette autoriserer denne lokale gjennomgangsutgaven. Det er ikke godkjenning av appimplementering, offentlig publisering, lisens, sensorlevering eller modellkall.

## Fil og identitet

- [Åpne gjennomgangsutgaven](../../output/pdf/ai-study-buddy-demo-strategisk-ledelse-v1-review.pdf).
- SHA-256: `fdfcc6f364c9eb11d5d880f9f77e9b3dc530c8f465fc2bdb46e76966059bd561`.
- Størrelse: 91 638 byte. 22 fysiske sider, nummerert 1-22.
- Fagmanuskript: ca. 4 685 ord, fordelt på 498 overskrifts-/tekst-/listeblokker. Forside og referansevedlegg inngår ikke i denne ordtellingen.
- Original T2: fortsatt 24 sider og SHA-256 `c7f568a234b9adcb2241c1c13fbf92bc0c803311ba08635d192efecc546edd29`. Originalen er ikke endret.
- PDF og lokale manus-/kontrollfiler er Git-ignorert. Ingen tillatelse til offentlig distribusjon er utledet av at denne filen er laget.

## Innhold og redaksjonelle valg

Alle sju forelesningsdeler er beholdt i opprinnelig rekkefølge. Camillas lesbare forklaringer, drøftinger, begreper, eksempler og lister er videreført så langt det lar seg gjøre uten det utelatte materialet. Det er ikke laget et Brief- eller Detailed-sammendrag av notatene; dette er en bearbeidet kildetekst.

- Alle 11 opprinnelige bildeobjekter er utelatt, inkludert bildene som ser ut som tabeller/matriser. Ingen figurer er tegnet av eller tolket til ny tekst.
- De to native tabellene på originalside 4-5 er fjernet som hele tabeller. Celleinnholdet er ikke gjort om til erstatningsprosa.
- Direkte engelske definisjonssitater og den lange oversatte strategidefinisjonen er erstattet med selvstendige forklaringer med faglig attribusjon. Bedriftenes direkte visjons-/misjonsutsagn og gjentatte definisjonssitater er fjernet. Vanlige fagtermer og korte uttrykk er beholdt; dette er ikke en garanti for at hvert ordvalg er undersøkt mot all faglitteratur.
- Rene bildetekster og henvisninger til bortfalte bilder er ryddet opp. De eksisterende verbale eksemplene er beholdt der de kan leses selvstendig.
- Usikker historisk datering, den ubekreftede Kiechel-prosenten, en udatert popularitetspåstand og unødvendige tall i strekkmål-eksemplet er utelatt eller tonet ned. Dette er dokumenterte redaksjonelle valg, ikke stille faglige rettelser. Andre tallpåstander er ikke dermed uavhengig validert.
- Enkel rettskriving, linjebryting og kjente navnefeil er rettet. Faglige henvisninger er samlet på side 21-22. Ingen antatte utgaver eller akademiske originalsidetall er fylt inn.

Den lokale [endringsoversikten](../../private/t2-demo-review/editorial-changes-private.json) dokumenterer de målrettede omskrivingene/utelatelsene. [Redigerbart manuskript](../../private/t2-demo-review/manuscript.md) og byggeskript ligger i samme private mappe. De er ikke ment for Git eller offentlig deling før gjennomgangen er ferdig.

## Ny paginering og kildegrunnlag

| Del | Starter på fysisk side i den nye PDF-en |
|---|---:|
| Om utgaven og innholdsfortegnelse | 1 |
| 1. Strategi, kompleksitet og ulike perspektiver | 2 |
| 2. Design og strategisk planlegging | 5 |
| 3. Visjoner, målstyring og strekkmål | 7 |
| 4. Posisjonering og kritikk av planperspektivet | 10 |
| 5. Ressurser, læring og dynamiske kapabiliteter | 13 |
| 6. Forretningsmodeller | 17 |
| 7. Innovasjon, digitalisering og tjenestefisering | 19 |
| Faglige henvisninger | 21 |
| Øvrige faglige spor | 22 |

Den foreslåtte faglige kildeteksten er **lesbar tekst på fysisk side 2-20**. Side 1 og referansevedlegget 21-22 er dokumentinformasjon, ikke grunnlag for de senere dekningspunktene. Ingen av de utelatte figurene eller tabellrelasjonene skal rekonstrueres som fakta. En side med deler av to forelesninger beholder sitt ene faktiske fysiske sidetall.

Den private [sideoversikten](../../private/t2-demo-review/review-page-map.json) har alle 22 sidespor, filnavn, hash og originalspråklig tekst fra denne PDF-en. [Redaksjonell sidekobling](../../private/t2-demo-review/editorial-page-crosswalk.json) viser hvilke sider i den nye utgaven hver manusblokk faktisk havnet på, og hvilke opprinnelige T2-sider redigeringen tok utgangspunkt i. Opprinnelig T2-side er kun redaksjonell proveniens; senere apphenvisninger skal vise den nye filen og dens fysiske sider.

Dette er **kontrollmateriale for gjennomgang**, ikke appens endelige snapshot, kontrakt, autoriserte lagrede sammendrag eller frosne dekningsforventninger. Ved en ny redigering endres hash og eventuelt sider; da må kontrollen kjøres på nytt før denne rapporten brukes som bevis.

## Utførte kontroller

| Kontroll | Resultat |
|---|---|
| Originale T1/T2/T3 sammenlignet med tidligere hash | Alle uendret |
| Ny PDF lest med pypdf og pdfplumber | Alle 22 sider lesbare, ingen erstatningstegn |
| Trykt sidenummer mot faktisk fysisk side | 22/22 samsvarer, inkludert totalen |
| Innholdsfortegnelse mot faktisk kapittelstart | Alle sju starter samsvarer; referanser starter på 21 |
| Manusblokker lokalisert på registrerte nye sider | 498/498, med NFC/whitespace-normalisering og uten fuzzy matching |
| Kjente sitat-/tabellutdrag som skulle bort | 15 negative kontrollprober består |
| Innlimte bilder | 0 |
| Vedlegg, annotasjoner, skjemafelt, kryptering | Ingen |
| Tegn utenfor horisontale innholdsmarger | Ingen funnet |
| Visuell kontroll | Alle 22 sider oversett i kontaktark; større stikkprøver av planleggingslisten, løpende prosa og referansesider; ingen observert avklipping/overlapping |

Alle sider er rendret på nytt etter siste innholdsendring. Kontrollen måler korrekt tekstplassering og dokumentstruktur, ikke om alle faglige påstander er sanne eller om en ekstern kilde støtter en hel påstand. Appens produksjonsvalidator er ikke implementert eller testet her.

Verktøy: ReportLab 4.4.10, pypdf 7.1.1, pdfplumber 0.11.11 og PDFium 5.15.2 i et separat lokalt verktøymiljø. Poppler er fortsatt utilgjengelig; rendering ble gjort med PDFium. ReportLab ble hentet som en gratis offentlig pakke; appens avhengigheter/låser ble ikke endret. Ingen provider-/modell-/token-/billingkall eller kostnadsfil ble brukt. [Maskinlesbart kontrollresultat](../../private/t2-demo-review/verification-results.json).

## Faglige referanser og punkter til gjennomgang

Sju sentrale publikasjoner er identifisert i referansevedlegget. Bibliografiske opplysninger er kontrollert mot tilgjengelig publikasjon/utgiverinformasjon, blant annet [Barney 1991](https://journals.sagepub.com/doi/epdf/10.1177/014920639101700108), [Strategy Safari-utgaven](https://www.pearson.com/en-nz/subject-catalog/p/strategy-safari-the-complete-guide-through-the-wilds-of-strategic-management/P200000005047/9780273719588), [Foss/Saebi](https://journals.sagepub.com/doi/pdf/10.1177/0149206316675927), [Geissdoerfer mfl.](https://www.sciencedirect.com/science/article/pii/S0959652618318961) og [Parida mfl.](https://www.mdpi.com/2071-1050/11/2/391). Foss/Saebi er presisert som 2016 på nett / 2017 i tidsskrift; Strategy Safari har copyright 2009 og utgivelsesdato 2008 hos forlaget. Hamann/Halw/Guenther er også identifisert med [DOI 10.1002/smj.3476](https://sms.onlinelibrary.wiley.com/doi/full/10.1002/smj.3476).

**Før distribusjonsgodkjenning bør Camilla særlig kontrollere:**

1. At omskrivingene av definisjoner fortsatt uttrykker det hun vil formidle, og at de redaksjonelle utelatelsene er akseptable.
2. De ufullstendige faglige sporene på side 22. De er beholdt ærlig som navn/år/titler fra notatene, ikke fremstilt som en fullstendig verifisert bibliografi. Ukjent lærebokdefinisjon og gamle eksterne sidetall er fjernet fra prosaen.
3. Faglige detaljer som er videreført fra hennes notater: MBO-tallene på side 8-9, Honda-eksemplet på side 12, skillet mellom VRIO og substituerbarhet på side 14, og historiske bedriftsutsagn i Ryanair-eksemplet på side 17-18. Disse er ikke uavhengig faktasjekket i sin helhet. Lokaliseringstesten godkjenner ikke faginnholdet.
4. Om den konkrete utgaven kan godkjennes til lokal demo, pakking og eventuelt avgrenset sensorlevering. Offentlig GitHub-bruk/lisens må fortsatt avklares uttrykkelig. Utelatte figurer/tabeller trenger ikke tillatelse for å være utelatt; de skal heller ikke følge med som vedlegg, skjermbilder eller råuttrekk.

Ingen ny lisens eller generell juridisk klarering er lagt til på Camillas vegne. T1/T3 er fortsatt private testdokumenter. Story 1.1 er fortsatt in-progress; Story 1.2-spesifikasjonen er draft og sprintoppføringen backlog. Ingen appkode, fire sammendragsvarianter, runtime-PDF-behandling eller senere funksjoner er startet i denne oppgaven.
