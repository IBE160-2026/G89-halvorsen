# AI Study Buddy – historie 4.8

## 2026-12-11 kl. 15:39 — Camilla Halvorsen

### Oppgave
Starte `/bmad-build` Story 4.8 med eksisterende PRD, arkitektur, kode og tester. Beholde nødvendige BMAD-/sikkerhetskontroller, én lokal Story-commit og samlet manuell Epic 4-gjennomgang; ingen push.

### Plan
- Gjenbruke gyldig Epic 4-cache, kanonisk Story 4.8 og ferdig 4.7. BMAD er rendret én gang for denne aktiveringen.
- Undersøke eksisterende tillatelser, appens eksplisitte servicekomposisjon og evalueringsunderlag uten privat PDF-/konto-/nøkkel-/hovedboktilgang.
- Følge [spesifikasjonen](../../../_bmad-output/implementation-artifacts/spec-4-8-pilot-live-study-evaluation-and-freeze-the-original-source-review-protocol.md) etter obligatorisk Checkpoint 1. Ingen nye utforskende underagenter eller runtime-testkjøringer.

### Resultat
Brukeren godkjente spesifikasjonen og ba om videreføring. Godkjenningen gjelder dokumentasjonsunderlaget, ikke private originaler, kontotilgang eller konkrete API-kall/kostnader. Pilotplan, protokollutkast, 24-case manifest, sjekkliste/evidensregister og README-refleksjon er ferdigstilt. Originalkilder, kart-/konfigurasjons-/tidsbindinger, faktisk pilot og etterfølgende frys står eksplisitt uavklart/blokkert. Ingen original-PDF, konto, nøkkel eller reell hovedbok er åpnet; ingen eksterne kall eller betalt pilot/test er utført.

Kun obligatorisk implementasjonsagent og tre kontekstfrie reviewlag ble brukt. Root leste hele diffen og kontrollerte alle sju kanoniske blokker og matrisens dokumentasjonskrav. Edge-/verifikasjonslagene hadde ingen funn; blind review ga ni konkrete presiseringer. Alle er rettet og auditert enkeltvis: eksplisitt36 initiale fullforsøk pluss3 pilot, separate pilot/fullcase-/forsøksgodkjenninger, øktbundet upload/acknowledgement/snapshot, deterministisk sampling etter mekanisk avvisning, hele items faktapåstander, vesentlig mening/kvalifikasjoner for Summary-dekning, eksplisitte SM-6-målefelt, versjonert freeze-/invalideringsformat og en portabel offline checker. Ingen nye utsatte feil.

Én innledende offlinekontroll bestod for12+6+6 caser og56 lokale Markdown-lenker. Etter reviewrettelsene ble kun én berørt sluttkontroll kjørt: `python3 evaluation/epic-4/check_integrity.py`; bestått for24 unike økter/eksakte kombinasjoner/settings/blockers,36 uavklarte initiale forsøk,56 Markdown-lenker og24 JSON-timinglenker. Separat leveranseaudit bekreftet alle63 allowlist-hasher uendret, evalueringsunderlag utenfor Docker, ingen reell kostnadsmappe og byteidentisk godkjent intensjon. Ingen app-/browser-/container-suite er gjentatt for dokumentasjonsendringen. Dette er underlagskontroll, ikke live-/kvalitets-/plattformbevis.

Spec-status done betyr ferdig godkjent dokumentasjonsleveranse; execution_status er blocked-pilot-and-freeze, og sprint review er eksplisitt kommentert som kun underlagsreview. Kanonisk Story4.8 er ikke fullført. Checkpoint `eb0d791a15259631ce63ae5fb92de8c6a6cde4aa` innarbeides med amend til én lokal Story-commit med forelder `b0da0fceab0183d0b04715a2ccf856de7297b669`, etter brukerens én-commit-regel foran separat loggcommit. Ingen push.

Fortsettelse15:39: Brukeren opplyser at nøkkel er lagt inn i `.env`, og ber om oppsettskontroll og konkret pilotforslag før noen API-kall. BMAD aktivert/rendret én gang for fortsettelsen. Lokal metadata/Git-kontroll bekreftet ordinær0600-fil, ignorert og ikke sporet; ingen filinnhold eller nøkkel er åpnet. Kodekontroll viser fortsatt ingen dotenv-loader eller live-servicekomposisjon. Autentisering er ikke verifisert, og dette er ikke rapportert som et fungerende API-oppsett.

Offentlige OpenRouter-modell-/nøkkel-/personverndokumenter er gjennomgått uten autentisering/API-kjøring. Modellsiden oppgir standard US$0.30 input/US$2.50 output per million; dette erstatter ikke endpoint-/reasoning-/request-/konto-/kostbevis. Registrerte demo-/originaltillatelser gir ingen ekstern behandlingstillatelse. Ingen T1–T3/PDF/konto/hovedbok er åpnet, og ingen API-kall er sendt.

Nytt [utførelsesutkast](../../../_bmad-output/implementation-artifacts/spec-4-8-authorised-t1-pilot-execution.md) beskriver eksplisitt backendtilkobling og foreslått, ennå ikke godkjent ramme: ett sanitert GET `/api/v1/key` uten studiemateriale, så høyst tre genereringer (T1 nb/brief Summary, Quiz, Flashcards), fast `google/gemini-3.5-flash-lite` / `google-vertex/global`, foreslått samlet US$1.05 og betinget US$0.35 per generering. Rammen krever verifisert gratis kontrollforespørsel, alle billed bounds og gjenværende original US$5 inkl. tidligere kostnader/holds; ellers stopp. Ingen ekstra probes/retries/retests er inkludert. Faktisk T1-identitet/rettighetsgrunnlag, separat lokal/API/privat evidensbruk og oppleggs-/kostgodkjenning er åpne spørsmål; BMAD step02 stopper før Checkpoint1/implementering. Eksisterende fryst forberedelsesspec er urørt. Ingen push.

### Åpne punkter
- Story 4.8 trenger faktisk tillatt T1-pilot og etterfølgende originalkildekalibrering/frys før full evaluering. Camilla må separat gi konkrete material-/evidenstillatelser og godkjenne API-kall/kostnader etter verifiserte provider-/konto-/kontekst-/regnskapsporter. Dokumentasjonsgodkjenning er ikke slik autorisasjon.
- Samlet manuell Epic 4-gjennomgang og tidligere plattform-/kvalitets-/oppryddingsbevis videreføres; ingen tidligere åpne punkter er lukket av denne forberedelsen.
