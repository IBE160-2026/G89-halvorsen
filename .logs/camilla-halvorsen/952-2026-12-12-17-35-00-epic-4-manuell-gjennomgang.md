# Epic 4 – samlet manuell gjennomgang

## 2026-12-12 kl. 17:35 — Camilla Halvorsen

### Oppgave
Starte lokal AI Study Buddy og hjelpe Camilla gjennom en kort manuell kontroll av
PDF-opplasting, sikkerhet, feil og brukerflyt. Kontrollere Docker/leveransekrav;
ingen ekte ekstern API-generering eller push uten ny godkjenning.

### Plan
- Gjenbruke gjeldende leveranse-/testbevis og starte nøkkelfri demo samt separat eksisterende testserver med ekte lokal forberedelse, syntetisk HTTPX-transport og utgående nettverk blokkert.
- Bruke bare nye eide syntetiske filer, midlertidige testbeløp og lokal Docker-hashkontroll uten nettverk/mount/download.
- Beholde alle manuelle observasjoner uverifisert til Camilla faktisk rapporterer resultatet; ingen generell Epic-lukking.

### Resultat
Ren arbeidskopi på8eb463b før kontroll. Begge servere startet med renset miljø,
ingen .env-loader og guard mot utgående socket/DNS. Lagret demo kjører på
http://127.0.0.1:8000 (capability saved); testserver på http://127.0.0.1:8017
(capability own-pdf). Begge svarte200 på helse og capability. Disse er lokale
kontrollkall, ingen ekstern provider/konto/token/generering. Ingen nøkkelverdi,
privat original eller ekte hovedbok er lest. Serverne står igjen for manuell bruk.

Eksisterende backend.tests.own_pdf_server bruker faktisk bounded PDF-preparering,
men kun HTTPX MockTransport, syntetiske verifikasjonsbevis og egen midlertidig
numeric-mappe. KI-lignende resultater er kontrollerte fixturer, ikke KI-genererte
resultater, kvalitetsbevis eller ekte kostoppgjør. Svarene siterer kun Owned useful
text. fra én eiet side. Derfor er upload-ok.pdf riktig for vellykket ende-til-ende-
flyt; vilkårlige andre PDF-er kan få kildeavvisning selv om lokal parsing virker.
Testserveren er et lokalt testverktøy, ikke en ny produksjons-/leveransemodus.

Opprettet bare eide syntetiske filer utenfor Git i
/private/tmp/ibe160-epic4-manual-20261212: upload-ok.pdf, damaged.pdf,
password-required.pdf, too-large.pdf (>10 MiB) og not-a-pdf.txt.
Appdata/syntetiske beløp ligger under runtime i samme midlertidige mappe.
Mac-filvelger: Cmd+Shift+G og lim inn mappestien. Ikke bruk sensitivt materiale.

Leveranseintegritet bestod116 krav, sju bundne blokker,64 inputs, tre autentiserte
bygde filer og489 lenker/ankre. Dette er metadata-/hashintegritet, ikke komplett
sensorberedskap. Ingen bred testpakke eller ny frontend-build gjentatt.

Begge eksisterende lokale image-tagger ai-study-buddy-demo:story-4.7 og :story-1.6
ble kontrollert mot dagens kildeinventar og native bygde filer med eksisterende
verified_image. Begge ble avvist: Selected image differs from the current manifest
or native built assets. Kontrollene brukte --pull=never, --network=none, read-only,
non-root og ingen host-mount; midlertidige containere er fjernet. Ingen nytt image
bygget eller offentlig register kontaktet. Konkret godkjenning for mulig offentlig
pinnet avhengighets-/basebildenedlasting og lokalt nytt bygg er spurt asynkront;
svaret avventes før den avhengige handlingen. Ingen KI-/API-myndighet følger.

### Manuell sjekkliste – foreløpig ikke observert

| Punkt | På8017 med syntetiske svar | Status |
|---|---|---|
| 1 | Velg upload-ok.pdf, språk/nivå. Uten avkrysset eksternbehandlingsbekreftelse skal oppstart være sperret; ny fil krever ny bekreftelse. | Ikke rapportert |
| 2 | Bekreft og velg Generate Summary. Sjekk faktisk PDF-kontroll/uttrekk og deretter syntetisk Summary; ingen privat nøkkel i UI/feil. | Ikke rapportert |
| 3 | Ny økt mellom forsøk: damaged.pdf, password-required.pdf, too-large.pdf og ikke-PDF hvis filvelger tillater. Tydelig feil/tiltak, ingen hengende spinner, ingen automatisk retry. | Ikke rapportert |
| 4 | Summary → Quiz → Flashcards; deretter motsatt rekkefølge. Eksplisitte funksjonsknapper, Confirm answer/låsing, feiltilbakemelding, resultat og restart; kort foran/bak/restart. Fixture-settene har ett item. | Ikke rapportert |
| 5 | View source: riktig fil/fysisk side/utdrag; lukking bevarer kortets viste svar, funksjonsretur bevarer kortposisjon men viser forsiden. Skriptlignende tekst skal være inert. | Ikke rapportert |
| 6 | Home/Continue bevarer progresjon. Cancel/Escape i New session bevarer innhold/fokus; bekreftet ny økt gir tom Home. Reload gjenoppretter ikke studiemateriale. | Ikke rapportert |
| 7 | Tab/Shift+Tab/Enter/Escape, synlig fokus og fokusretur; zoom/smal skjerm uten tapte kontroller. Dette erstatter ikke full device/screen-reader/UJ-1-evidens. | Ikke rapportert |

På8000 kan den godkjente lagrede demoen testes separat i begge språk og begge
Summary-nivåer. Use my own PDF er kun informasjon i denne standardkomposisjonen.

### Åpne punkter
- Camilla må rapportere faktiske manuelle resultater før noen av punktene kan bestås; avtalt samlet Epic4-review er startet, ikke fullført.
- Ekte Summary/Quiz/Flashcards-generering, Google/Vertex-skjemaaksept, faktisk kvalitet/kildestøtte, konto/kostoppgjør, T1-pilot og24-case/SM-6 gjenstår; ingen nye eksterne API-kall er tillatt her.
- Begge lokale Docker-tagger avviker fra dagens pakke. Nytt kontrollert bygg og berørt oppstart/paritet/livssyklus avventer konkret offentlig-avhengighets-/byggesvar; ingen uverifisert image-PASS.
- Oppgavetekst/full rubrikk/eksakt frist, native Windows, faktisk device/screen-reader/observert UJ-1 og øvrige dokumenterte bevisgap må avklares før komplett beredskap. Eksisterende demo-PDF-godkjenning gjenbrukes.
- De to lokale testserverne skal stoppes når gjennomgangen er ferdig; avslutt aktive økter først. Ikke slett faktisk hovedbok eller originalfiler som del av testopprydding.
