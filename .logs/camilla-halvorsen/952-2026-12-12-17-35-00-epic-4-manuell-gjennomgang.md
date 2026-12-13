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


## 2026-12-13 kl. 20:38 — Camilla Halvorsen

### Oppgave
Rette rapporterte feil i upload-ok/passord/skadet/stor PDF og undersøke deaktivert
Continue. Verifisere hele syntetiske flyten i begge språk, BMAD-review og én lokal
commit med logg; ingen eksterne API-kall eller push.

### Plan
Gjenskape i separat lokal fixture8027 uten å tilbakestille eierens økt under
undersøkelsen; bevare origin-/kilde-/ack-/kostgrenser. Avgrenset BMAD One-Shot
for små eksisterende kodebaner, fokuserte tester og mekaniske fingeravtrykk;
[rettingsspec](../../_bmad-output/implementation-artifacts/spec-fix-manual-own-pdf-errors.md).

### Resultat
Camillas manuelle feilrapport er registrert som faktisk rapportert feil, ikke som
bestått gjennomgang. Fersk TestClient og Chromium på127.0.0.1 kunne gjenskape
vellykket forberedelse/generering (syntetisk), protected/damaged-koder og riktige
meldinger. localhost-origin på registrering gir403 invalid-request, som tidligere
endte generisk. Det forklarer en bekreftet URL-feil, men er ikke påstått som eksakt
årsaksbevis for hver eneste opprinnelige feilmelding eller gammel servertilstand.

Rettet backend til trygg GET/HEAD-UI-videresending fra localhost til konfigurert
127.0.0.1. API-mutasjoner blir aldri videresendt; localhost/ondsinnet Origin er
fortsatt avvist, og sikkerhetsheadere beholdes. Generell invalid-request på kanonisk
adresse ber ikke lenger brukeren laste om og miste godkjent arbeid.

Rettet frontend: filfeil forsvant ved språk-/nivåvalg fordi update tømte message.
For stor PDF viser nå eksplisitt10MiB-beskjed som blir stående; gyldig gjenvalg
fjerner feilen og krever ny bekreftelse. Etter terminal filavvisning er Continue
korrekt deaktivert fordi ingen studiemateriale er opprettet; Home forklarer dette.
FR-41/43 og SR-2/3 krever relevant ny-fil/manuell retry og bevaring av allerede
godkjent materiale, ikke videreføring til ikke-eksisterende innhold. Passord/skade
avvises før simulert generering med konkret beskjed og New session for annen PDF.

Faktisk kjørte kontroller:
-49 bootstrap/journey-tester bestod. Etter utvidede redirect/security-asserts
bestod berørte bootstrap41/41. Ingen bred backend-suite.
-Fem endelige bygde Chromium-caser bestod på7,8s: nb/brief og en/brief gjennom
Summary, Quiz og Flashcards; protected/damaged/too-large med presis feil og ingen
falsk Continue. Etter too-large prøver testen gyldig upload-ok, ny bekreftelse og
alle tre funksjoner. Den opprinnelige upload-ok er byte-identisk med browser-fixturen.
-Tre eksisterende browserregresjoner bestod på5,4s: zero Quiz/Flashcards bevarer
annet materiale, og manuell retry fra annen visning treffer kun feilet Summary.
-Frontend build/lint bestod.53 kontekst-/sikkerhetstester består samlet:52 ordinært,
én loopback-listener-test først stoppet av sandbox og deretter bestått med nødvendig
lokal socketrettighet. Ingen sikkerhetstest svekket.
-13 leveranseregresjoner og integritet116 krav/sju blokker/64 inputs/tre bygde
hashverdier/491 lenker består. Nytt hoved-JS er index-Cw0dBJeI.js. Berørte
kontekst-/buildhashverdier er oppdatert; historiske12-desemberbevis oppgraderes ikke.
Portabel kildeidentitet er SHA-256 per fil med nåbar basisfd7e33f; lokalt git-tree
snapshot er kun diagnostikk og kan mangle fra en klon.

BMADs One-Shot-blindreview ga fem funn; alle vurdert og rettet (adressebetinget
veiledning, logglenker/resultater, portabel identitet, reseleksjon og sikkerhetens
negative grener). Ingen nye utsatte reviewfunn. Godkjenningen av manuell Epic4-
gjennomgang er fortsatt ikke utledet av automatiserte kontroller.

Testserver8027 er stoppet. De tidligere8017/8000-prosessene er stoppet og erstattet
med rettet kode, renset miljø og outbound-guard.8017 bruker ny separat midlertidig
fixture-root;8000 er fortsatt nøkkelfri lagret demo. Begge localhost-UI-adresser
videresendes og svarer200 på127.0.0.1; capability er henholdsvis own-pdf og saved.
Ingen .env/verdi, private originaler/resultater eller faktisk hovedbok er lest;
ingen eksterne provider-/konto-/tokenkall, faktiske beløpsendringer, imagebygg eller
push. Alle genereringssvar og numeric-beløp er syntetiske og isolerte.

#### Manuell reaksept — 13. desember 2026

Camilla bekrefter gjennomført manuell PDF-retest på localhost:8017 etter
rettingen i `b5edd71`. Følgende observerte resultater registreres **bestått**
på grunnlag av eierens uttrykkelige rapport:

| Testfil | Rapportert observasjon | Manuelt resultat |
|---|---|---|
| upload-ok.pdf | Summary, Quiz, Flashcards og View source fungerer med simulerte KI-svar. | Bestått |
| damaged.pdf | Avvises med tydelig feilmelding. | Bestått |
| password-required.pdf | Avvises med tydelig feilmelding. | Bestått |
| too-large.pdf | Avvises med tydelig10MiB-grense; ny fil kan velges. | Bestått |

Dette lukker manuell reaksept for de fire rapporterte filtilfellene. Opplysningene
er eierobserverte, ikke en ny automatisert testkjøring. Den nye rapporten angir
ikke en særskilt språk-/nivåmatrise eller browser-/device-konfigurasjon; tidligere
automatiserte nb/en-kontroller forblir separate. Ingen flere manuelle detaljer,
rekkefølger, fokus-/skjermleser-/øktoppryddingskontroller eller hele Epic4 er
utledet som bestått. Simulerte svar beviser ikke ekte API-generering, modellens
kvalitet/kildestøtte eller faktisk kostoppgjør. Live4.8/4.9 og øvrige åpne bevisgap
beholder statusen sin. Kun logg/issues endret; ingen nye tester, API-kall eller push.

### Åpne punkter
- De fire PDF-filtilfellene er manuelt reakseptert/bestått13.desember etter Camillas rapport. Øvrige uobserverte deler av samlet Epic4-gjennomgang gjenstår; ingen generell Epic4-lukking.
- Live4.8/4.9 (HTTP400/remote skjemaaksept, faktisk kvalitet/kost/hold,24-case/SM-6), Docker-image/paritet, Windows/device/screen-reader/UJ-1 og oppgave/rubrikk/frist er fortsatt uverifisert som tidligere. Ingen ny ekstern myndighet gitt.
- Stopp de to lokale serverne etter manuell gjennomgang; ikke slett ekte hovedbok eller originaler.
