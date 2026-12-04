# AI Study Buddy – lokale studieplasser

## 2026-12-04 kl. 20:06 — Camilla Halvorsen

### Oppgave
Undersøke meldingen «Both local study spaces are occupied» og gjøre appen klar for manuell Epic 1-gjennomgang uten å slette ønsket arbeid eller endre grensen på to samtidige økter.

### Plan
- Avklare om brukeren har arbeid som skal beholdes før eventuell avslutning av gamle økter.
- Kontrollere kjørende server, eksisterende øktregler og tilgjengelig kapasitet uten å endre kode.
- Prøve ny økt og lagret sammendrag gjennom eksisterende lokale API-er; avslutte kun egne kontrolløkter.

### Resultat
Brukeren bekreftet uttrykkelig: «Nei – gamle lokale testøkter kan avsluttes». Ingen eksisterende brukerøkt ble likevel avsluttet: kapasiteten var allerede tilgjengelig ved kontrollen.

Native server ble identifisert som PID 23027, startet 2026-12-04 kl. 19:28:19 med `.venv/bin/python -m backend.app.main`, på `127.0.0.1:8000`. Serveren ble ikke stoppet eller startet på nytt.

Kodegjennomgangen viste prosesslokalt øktminne, to plasser, 30 minutters lease og periodisk opprydding. Ny opprettelse rydder også utløpte økter før kapasitetskontroll. Godkjent klientkontakt, blant annet heartbeat fra synlig fane, kan fornye leasen. Oppdatering av siden mister klientens øktidentitet; en forlatt serverøkt håndteres videre av eksisterende utløpsregler. Kapasitetsmeldingen utløser ikke automatisk retry.

Et forsøk på skrivebeskyttet inspeksjon av prosessminnets øktmetadata med CPython `sys.remote_exec` ble avvist av macOS med manglende tilgang til prosessens task-port. Diagnostikkoden ble ikke kjørt i serveren. Ingen sikkerhetsinnstillinger ble endret; midlertidige diagnostikkfiler ble fjernet. Appen har ikke økthistorikk eller et administrativt liste-endepunkt. Dermed kunne tidligere øktidentiteter, siste kontakt og den konkrete historiske årsaken til avvisningen ikke fastslås. Det er ikke dokumentert at akkurat de tidligere øktene utløp.

Faktisk lokal API-kontroll, uten KI-kall eller kostnader:

- En første ny kontrolløkt ble opprettet og deretter avsluttet med sin egen identitet.
- To nye kontrolløkter ble holdt samtidig (`en/brief` og `nb/detailed` for `strategisk-ledelse-v2`). Begge ble opprettet. Dette bekreftet at begge plassene var ledige ved kontrollen.
- En tredje samtidig opprettelse ble avvist med `capacity`, som forventet.
- Den første økten startet det lagrede sammendraget og nådde `accepted` innen fem sekunder. Språk, detaljnivå og ikke-tomme kildehenvisninger ble kontrollert.
- Begge kontrolløktene ble avsluttet gjennom eksisterende `/api/study/end`. Etterfølgende lesing av deres identiteter ga `unavailable`.

Ingen andre økter ble avsluttet. Ingen appkode, arkitektur, øktgrense, sikkerhetskrav, sprintstatus eller akseptansekriterier ble endret. Ingen nye Stories, push eller KI-kall. Serveren kjører videre på **http://127.0.0.1:8000**. Brukeren kan velge **Try again** i den eksisterende fanen for å prøve på nytt med de beholdte valgene.

### Åpne punkter
Ingen nye prosjektpunkter. Tidligere registrerte manuelle, faglige og Windows-kontroller for Epic 1 beholdes uendret i `issues.md`.
