# Brug dine Obsidian-noter med AI
**Guide til kurset Anvendelse af kunstig intelligens · EK · Tue Hellstern**

Denne guide hjælper dig med at forbinde dine Obsidian-noter med Claude Desktop. Når opsætningen er færdig, kan du bede AI om at finde, forklare og sammenholde indhold fra dine egne noter.

!!! note "Om guiden"
    Guiden er oprindeligt lavet til et 8-ugers AI-forløb og er tilpasset dette kursus. Eksemplerne bruger fiktive virksomheder, bl.a. Ravnsø Boligservice A/S, som også er kursets gennemgående case.

Du behøver ikke kunne programmere. Følg trinnene i rækkefølge, og kør kun én kommando ad gangen.

**Første mål er at få løsningen til at virke med nogle få øvelsesnoter.** Derefter kan du forbinde din rigtige notesamling.

---

## 1. Hvad får du ud af løsningen?

Du kan eksempelvis bede Claude om at:

- Finde dine noter om et bestemt emne.
- Forklare et vanskeligt begreb med udgangspunkt i dine kursusnoter.
- Sammenligne det, du skrev i forskellige kursusgange.
- Lave repetitionsspørgsmål og små quizzer.
- Finde mangler eller modstridende oplysninger i dine noter.
- Udarbejde et udkast til en opsummering.

Claude får adgang gennem nogle afgrænsede værktøjer. I standardopsætningen kan løsningen **læse og søge, men ikke ændre dine noter**.

### De forskellige dele — kort fortalt

| Del | Opgave |
|---|---|
| **Obsidian** | Her skriver og organiserer du dine noter. |
| **Din vault** | Den mappe på computeren, der indeholder dine Obsidian-noter. |
| **Ollama** | Omdanner tekst til tal, der gør det muligt at søge efter betydning. |
| **ChromaDB** | Gemmer søgeindekset lokalt. |
| **MCP-serveren** | Forbinder Claude med de tilladte funktioner i løsningen. |
| **Claude Desktop** | Her stiller du spørgsmål og får svar. |

Du behøver ikke huske navnene for at bruge løsningen.

**For de nysgerrige:** MCP er forbindelsen til værktøjerne. RAG er fremgangsmåden, hvor AI først henter relevante tekststykker og derefter bruger dem i sit svar.

---

## 2. Hvad skal være klar?

Du skal bruge:

- En Windows-computer. Bruger du Mac, så se boksen nedenfor.
- Obsidian.
- Python 3.12, 64-bit.
- Ollama.
- Claude Desktop og en konto, du kan bruge.
- Projektet `obsidian-local-rag` som ZIP-fil: [hent obsidian-local-rag.zip](../materialer/obsidian-local-rag.zip).
- Internet under installationen og ved brug af Claude.

Download programmerne fra deres officielle hjemmesider:

- [Obsidian](https://obsidian.md/)
- [Python](https://www.python.org/downloads/windows/)
- [Ollama](https://ollama.com/download/windows)
- [Claude Desktop](https://claude.ai/download)

Vælg **Add Python to PATH**, hvis valgmuligheden vises under Python-installationen.

Brug **Claude Desktop-programmet** til denne opsætning. Guiden beskriver ikke opsætning i en browser.

!!! tip "Mac"
    Projektet virker også på Mac. Brug Terminal i stedet for PowerShell, og kør scripts med `.sh` i stedet for `.ps1`:

    | Windows | Mac |
    |---|---|
    | `.\scripts\Install.ps1` | `sh scripts/install.sh` |
    | `notepad .env` | `open -e .env` |
    | `.\scripts\Verify.ps1` | `sh scripts/verify.sh` |
    | `.\scripts\Index.ps1` | `sh scripts/index.sh` |
    | `.\scripts\Configure-Claude.ps1 -Apply` | `sh scripts/configure-claude.sh --apply` |

    Stierne i `.env` skrives som fx `/Users/dit-navn/Documents/AI-kursus-noter`. Filen `.env` er skjult i Finder. Tryk Cmd+Shift+. for at se den.

### Hvis det er din første gang med PowerShell

PowerShell er et program, hvor du giver computeren skriftlige kommandoer.

Når guiden viser:

```powershell
.\scripts\Install.ps1
```

skal du kopiere linjen, sætte den ind i PowerShell og trykke Enter.

Du skal **ikke** kopiere teksten foran markøren, eksempelvis:

```text
PS C:\AI-kursus\obsidian-local-rag>
```

Det er blot PowerShell, der viser, hvilken mappe du står i.

---

## 3. Hold tre mapper adskilt

Opsætningen bruger tre forskellige mapper:

| Mappe | Indhold | Eksempel |
|---|---|---|
| Projektmappe | Programmer og installationsfiler | `C:\AI-kursus\obsidian-local-rag` |
| Obsidian-vault | Dine noter | `C:\Users\DIT_NAVN\Documents\AI-kursus-noter` |
| Datamappe | Søgeindeks og eventuelle sikkerhedskopier | `C:\Users\DIT_NAVN\ObsidianRagData` |

**Datamappen skal ligge uden for din vault.** Projektmappen bør også ligge uden for din vault, så projektets vejledninger ikke bliver blandet ind i dine kursusnoter.

`DIT_NAVN` er en pladsholder. Erstat den med dit faktiske Windows-brugernavn, eller kopier stien fra Stifinder.

### Find stien til din vault

En vault er selve mappen med dine noter — ikke en enkelt note og ikke undermappen `.obsidian`.

Find notesamlingens mappe i Stifinder. Klik i adresselinjen øverst, og kopier hele stien.

Hvis du er i tvivl, så få mig til at hjælpe med netop dette trin.

---

## 4. Pak projektet ud

1. Hent [obsidian-local-rag.zip](../materialer/obsidian-local-rag.zip).
2. Højreklik på filen, og vælg **Udpak alle**.
3. Åbn den udpakkede mappe.
4. Find projektmappen, der indeholder:
   - `README.md`
   - `.env.example`
   - `server.py`
   - Mappen `scripts`

ZIP-filen kan indeholde en ekstra mappe omkring projektet. Du skal ind i den mappe, hvor ovenstående filer ligger.

**Kør ikke projektet direkte inde fra ZIP-filen.**

Flyt projektet til sin faste placering nu. Hvis du senere flytter det, skal forbindelsen til Claude konfigureres igen.

---

## 5. Åbn PowerShell i projektmappen

Åbn projektmappen i Stifinder.

Klik i adresselinjen, skriv:

```text
powershell
```

og tryk Enter.

Kontrollér, at du står det rigtige sted:

```powershell
Get-ChildItem
```

Du skal kunne se blandt andet `README.md`, `server.py` og mappen `scripts`.

---

## 6. Installer projektet

Kør:

```powershell
.\scripts\Install.ps1
```

Installationen opretter et separat Python-miljø og installerer projektets nødvendige pakker. Den opretter også konfigurationsfilen `.env`.

Vent, til PowerShell igen er klar til en ny kommando.

### Hvis Windows blokerer scriptet

Hvis fejlbeskeden handler om, at scripts ikke må køres, kan du på din egen computer bruge:

```powershell
Get-ChildItem -LiteralPath .\scripts -Filter *.ps1 | Unblock-File
```

Prøv installationskommandoen igen.

Hvis den stadig bliver blokeret, kan følgende tillade scripts i det aktuelle PowerShell-vindue:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Kør derefter:

```powershell
.\scripts\Install.ps1
```

På en arbejds- eller skolecomputer skal du følge organisationens regler. Bed mig eller IT om hjælp, hvis indstillingerne er administreret.

### Hvis `python` ikke findes

Kontrollér først, at Python 3.12 er installeret. Luk og åbn PowerShell igen efter installationen.

Du kan også angive hele stien til Python:

```powershell
.\scripts\Install.ps1 -Python 'C:\Users\DIT_NAVN\AppData\Local\Programs\Python\Python312\python.exe'
```

Stien kan være anderledes på din computer. Brug den faktiske installationssti.

**Du behøver ikke kommandoen `py` til dette projekt.**

---

## 7. Indstil, hvilke noter løsningen må læse

Åbn konfigurationsfilen:

```powershell
notepad .env
```

Find og ret disse linjer:

```ini
VAULT_PATH=C:/Users/DIT_NAVN/Documents/AI-kursus-noter
DATA_DIR=C:/Users/DIT_NAVN/ObsidianRagData
ALLOW_WRITES=false
```

Erstat eksempelstierne med dine egne.

Bemærk:

- `VAULT_PATH` skal være en eksisterende mappe.
- `DATA_DIR` oprettes automatisk.
- `DATA_DIR` må ikke ligge inde i `VAULT_PATH`.
- Brug gerne `/` i stierne som i eksemplet.
- Behold `ALLOW_WRITES=false` under den første opsætning.
- Gem filen som `.env`, ikke `.env.txt`.

### Start med øvelsesnoter

Opret gerne en separat vault i Obsidian med navnet **AI-kursus-noter**.

Lav en note med titlen `Min første AI-note` og skriv:

```text
# Min første AI-note

På AI-kurset vil jeg lære at bruge AI til at organisere min viden.

Mit øvelsesprojekt hedder Fyrtårn.

Jeg vil især undersøge, hvordan AI kan hjælpe med mødeforberedelse.
```

Sørg for, at `VAULT_PATH` peger på denne vault.

### Udelad bestemte mapper

Standardopsætningen indeholder:

```ini
EXCLUDE_DIRS=Templates,Private
```

Mapper med disse navne bliver udeladt på alle niveauer. Du kan tilføje flere navne adskilt af komma:

```ini
EXCLUDE_DIRS=Templates,Private,Fortroligt
```

Brug kun materiale, du må anvende i kurset og med Claude.

---

## 8. Start Ollama og hent søgemodellen

Start Ollama fra Windows’ Start-menu.

Kør derefter i PowerShell:

```powershell
ollama pull nomic-embed-text
```

Første download kan tage lidt tid.

Kontrollér derefter:

```powershell
ollama list
```

Du skal kunne se `nomic-embed-text` i listen.

Modellen bruges til søgning i dine noter. Det er fortsat Claude, der formulerer svarene.

---

## 9. Kontrollér opsætningen

Kør:

```powershell
.\scripts\Verify.ps1
```

Et vellykket resultat kan blandt andet indeholde:

```text
"ollama": "ok"
"dimensions": 768
```

Du bør også se værktøjerne:

```text
search_notes
read_note
list_notes
index_status
refresh_index
```

**Det er normalt, at antallet af noter og tekstbidder er 0 på dette tidspunkt.** Søgeindekset er endnu ikke oprettet.

Hvis kontrollen viser en fejl, så løs den før næste trin. Brug fejlfindingsafsnittet sidst i guiden.

---

## 10. Opret søgeindekset

Kør:

```powershell
.\scripts\Index.ps1
```

Indeksering betyder, at løsningen læser dine noter og gør dem klar til søgning.

Et resultat kan se sådan ud:

```json
{"updated": 3, "unchanged": 0, "deleted": 0, "errors": [], "chunks": 20}
```

Tallene vil være anderledes hos dig.

| Felt | Betydning |
|---|---|
| `updated` | Nye eller ændrede noter, der er behandlet |
| `unchanged` | Noter, der allerede var opdaterede |
| `deleted` | Fjernede noter, hvis gamle indhold er ryddet fra indekset |
| `errors` | Fejl under behandlingen |
| `chunks` | Samlet antal tekstbidder i indekset |

**`"errors": []` betyder, at kørslen ikke rapporterede fejl.**

En lang note deles i flere tekstbidder. Derfor er antallet af `chunks` ofte større end antallet af noter.

Indekseringen sletter ikke dine originale noter.

---

## 11. Forbind løsningen med Claude Desktop

Opret først konfigurationen:

```powershell
.\scripts\Configure-Claude.ps1
```

Det genererer filen:

```text
claude_desktop_config.generated.json
```

Du kan åbne den med:

```powershell
notepad claude_desktop_config.generated.json
```

Kontrollér, at stierne peger på din projektmappe. Bed mig om hjælp, hvis indholdet er svært at vurdere.

Tilføj derefter forbindelsen:

```powershell
.\scripts\Configure-Claude.ps1 -Apply
```

Scriptet tager en sikkerhedskopi af en eksisterende Claude-konfiguration og bevarer andre forbindelser.

**Luk Claude Desktop helt**, også via ikonet ved uret, hvis programmet stadig kører der. Åbn det igen.

---

## 12. Prøv forbindelsen i Claude

Start en ny samtale i Claude Desktop, og skriv:

> Brug index_status til at kontrollere forbindelsen. Vis derefter de noter, du har adgang til, med list_notes.

Hvis dine noter bliver vist, så prøv:

> Brug search_notes til at finde mine noter om projekt Fyrtårn. Fortæl, hvad projektet handler om, og angiv filnavn og linjer som kilde.

Bed derefter om at læse hele noten:

> Brug read_note til at læse hele den relevante note. Lav en kort opsummering i tre punkter.

**Opsætningen er klar, når Claude kan finde en note og gengive noget, du selv har skrevet i den.**

---

## 13. Sådan bruger du løsningen i hverdagen

Din normale arbejdsgang er:

1. Skriv eller ret noter i Obsidian.
2. Kør indekseringen igen.
3. Stil spørgsmål i Claude Desktop.
4. Kontrollér svaret mod de angivne noter.

### Efter nye eller ændrede noter

Kør fra projektmappen:

```powershell
.\scripts\Index.ps1
```

Løsningen behandler kun nye eller ændrede noter og rydder op efter slettede noter.

Du behøver ikke geninstallere projektet.

Du kan også bede Claude:

> Brug refresh_index til at opdatere søgeindekset.

Brug helst PowerShell ved den første indeksering eller efter store ændringer. Det kan tage længere tid, end Claude vil vente på et værktøj.

### Hvis du ændrer `VAULT_PATH`

1. Gem den nye sti i `.env`.
2. Kør `Index.ps1` igen.
3. Luk Claude Desktop helt, og åbn det igen.

Du behøver ikke køre installationen igen.

### Når du starter computeren igen

Sørg for, at Ollama kører, og åbn Claude Desktop. Claude starter selv MCP-serveren gennem den gemte konfiguration.

Du skal ikke manuelt starte `server.py`.

---

## 14. Gode spørgsmål til dine noter

Jo tydeligere du beskriver opgaven, desto nemmere er det at kontrollere svaret.

En god forespørgsel indeholder:

- Hvad du vil vide.
- Hvilket materiale Claude skal bruge.
- Hvordan svaret skal se ud.
- Et krav om kilder og tydelig usikkerhed.

### Find viden

> Brug search_notes til at finde mine noter om promptteknik. Opsummer de vigtigste pointer, og angiv filnavn og linjer. Sig tydeligt, hvis mine noter ikke besvarer spørgsmålet.

### Få en enkel forklaring

> Find mine noter om RAG. Forklar begrebet for en nybegynder med et konkret eksempel. Skeln mellem det, der står i mine noter, og dine egne supplerende forklaringer.

### Sammenlign kursusgange

> Find mine noter fra gang 2 og gang 5 om brug af AI. Sammenlign mine overvejelser. Hvad er blevet mere konkret, og hvilke spørgsmål står stadig åbne? Angiv kilder.

### Forbered dig til næste undervisningsgang

> Brug mine seneste kursusnoter til at foreslå fem repetitionsspørgsmål. Stil ét spørgsmål ad gangen, og vent på mit svar, før du giver feedback.

### Find huller i din forståelse

> Læs mine noter om embeddings. Peg på begreber, jeg nævner uden at forklare, og stil tre spørgsmål, der kan hjælpe mig videre. Undlad at fremstille manglende forklaringer som faktuelle fejl.

### Lav et udkast

> Brug mine noter om mødeforberedelse til at lave et kort udkast til en tjekliste. Vis udkastet i samtalen. Angiv, hvilke noter du har brugt.

### Når søgningen ikke finder det rigtige

Prøv andre ord, et konkret projektnavn eller en smallere forespørgsel.

Du kan også skrive:

> Vis først mine noters filnavne med list_notes, så vi kan finde den rigtige note.

Semantisk søgning finder tekst med beslægtet betydning. Den er ikke en garanti for at finde alt relevant materiale.

---

## 15. Brug løsningen gennem kurset

Nedenstående er en arbejdsrutine, der kan bruges uanset kursets konkrete emner.

### Efter hver undervisningsgang

Lav en note med en tydelig titel, eksempelvis:

```text
Gang 3 - Mine erfaringer med AI
```

Brug gerne disse overskrifter:

```text
# Gang 3 - Mine erfaringer med AI

## Det lærte jeg

## Det prøvede jeg

## Det virkede godt

## Det var svært

## Spørgsmål til næste gang
```

Opdater indekset, og bed Claude hjælpe dig med repetition.

### Halvvejs i forløbet

Bed Claude sammenholde dine noter:

> Gennemgå mine kursusnoter indtil nu. Hvilke emner går igen, hvilke fremskridt har jeg selv beskrevet, og hvilke spørgsmål har jeg endnu ikke fulgt op på? Angiv kilder.

### Ved kursets afslutning

> Brug mine noter fra kursets 11 gange til et udkast til min personlige AI-arbejdsguide. Beskriv mine anvendelser, erfaringer og næste skridt. Skeln mellem dokumenterede erfaringer og dine forslag.

Læs og ret altid udkastet selv. Dine noter kan være ufuldstændige, og Claude kan fortolke dem forkert.

---

## 16. Vil du lade Claude skrive noter?

**Dette trin er valgfrit. Spring det over, hvis du kun vil læse og søge.**

Standardopsætningen bruger:

```ini
ALLOW_WRITES=false
```

Hvis du vil afprøve skrivning:

1. Brug først en øvelses-vault.
2. Åbn `.env`.
3. Ret til:

```ini
ALLOW_WRITES=true
WRITE_SUBDIR=AI Inbox
```

4. Gem filen.
5. Luk Claude Desktop helt, og åbn det igen.

Claude får nu værktøjet `write_note`. Det må kun skrive i den valgte undermappe, her `AI Inbox`.

Prøv denne arbejdsgang:

> Lav et udkast til en opsummering af mine noter om RAG. Vis mig teksten først. Vent med at gemme, til jeg har godkendt den.

Når du har læst udkastet:

> Gem det godkendte udkast som AI Inbox/RAG-opsummering.md med write_note.

Ved ændring af en eksisterende note kræver værktøjet notens aktuelle kontrolværdi fra `read_note`. Det hjælper med at undgå, at ændringer overskrives ved en fejl. Der gemmes desuden en sikkerhedskopi ved erstatning.

**Der er ikke indbygget et særskilt godkendelsesvindue i serveren.** Instruktionen om at vente på godkendelse er en del af samtalen. Behold skriveadgang slået fra, hvis du vil have den stærkeste begrænsning.

Kør indekseringen efter nye eller ændrede noter.

---

## 17. Hvad er lokalt, og hvad sendes til Claude?

Følgende ligger lokalt på din computer:

- Dine Obsidian-noter.
- Søgeindekset i ChromaDB.
- Beregningen af embeddings med Ollama.
- MCP-serveren og eventuelle sikkerhedskopier.

Når Claude bruger `search_notes` eller `read_note`, bliver de returnerede tekststykker eller noter gjort tilgængelige for Claude.

**Lokal søgning betyder derfor ikke, at hele AI-samtalen er lokal.**

Undlad personfølsomme oplysninger, fortrolige arbejdsdokumenter og andre menneskers private data, medmindre du har et passende grundlag og følger relevante regler og aftaler.

Tag almindelig sikkerhedskopi af din vault. Projektets sikkerhedskopier ved overskrivning erstatter ikke en samlet backup.

---

## 18. Fejlfinding

### »DATA_DIR must be outside the vault«

Datamappen ligger inde i din notesamling.

Åbn:

```powershell
notepad .env
```

Vælg en datamappe uden for din vault, eksempelvis:

```ini
DATA_DIR=C:/Users/DIT_NAVN/ObsidianRagData
```

Gem, og kør kontrollen igen.

### »VAULT_PATH must be an existing directory«

Stien til dine noter findes ikke eller er forkert skrevet.

Kopiér stien fra Stifinder. Den skal pege på en mappe, ikke en enkelt note.

### Ollama svarer ikke

Start Ollama fra Start-menuen, og prøv:

```powershell
ollama list
```

Kør derefter:

```powershell
.\scripts\Verify.ps1
```

### Modellen findes ikke

Kør:

```powershell
ollama pull nomic-embed-text
```

Kontrollér, at `.env` indeholder:

```ini
EMBED_MODEL=nomic-embed-text
```

### Indekseringen viser 0 noter

Kontrollér:

- Peger `VAULT_PATH` på den rigtige mappe?
- Indeholder den `.md`-filer?
- Ligger noterne i en udeladt mappe?
- Er noterne gemt som UTF-8?

Løsningen læser Markdown-noter. Den indekserer ikke PDF-filer, Word-filer eller billeder.

### Claude finder ikke en ny note

Kør:

```powershell
.\scripts\Index.ps1
```

Bed derefter Claude søge igen.

### Claude kan ikke se værktøjerne

Kontrollér først:

```powershell
.\scripts\Verify.ps1
```

Hvis kontrollen lykkes, kør:

```powershell
.\scripts\Configure-Claude.ps1 -Apply
```

Luk Claude Desktop helt, og åbn det igen. Hvis det stadig ikke virker, så få mig til at hjælpe med Claude-konfigurationen.

### Skriveværktøjet mangler

Det er normalt, når:

```ini
ALLOW_WRITES=false
```

Læs afsnit 16, hvis du ønsker at aktivere skrivning.

### Du får en konflikt ved ændring af en note

Noten kan være ændret, siden Claude læste den.

Bed Claude læse den igen og vise den foreslåede ændring på ny. Undlad at bede om blind overskrivning.

### Sådan beder du om hjælp

Send mig:

1. Den kommando, du kørte.
2. Hele fejlbeskeden.
3. Hvilket trin i guiden du er nået til.

Undlad at sende private noter eller adgangsoplysninger.

---

## 19. Hurtig huskeseddel

Kommandoerne køres i projektmappen.

**Kontrollér opsætningen:**

```powershell
.\scripts\Verify.ps1
```

**Opdater søgeindekset:**

```powershell
.\scripts\Index.ps1
```

**Åbn indstillingerne:**

```powershell
notepad .env
```

**Opret en konfiguration til gennemsyn:**

```powershell
.\scripts\Configure-Claude.ps1
```

**Tilføj forbindelsen til Claude Desktop:**

```powershell
.\scripts\Configure-Claude.ps1 -Apply
```

**Daglig rutine:** Skriv noter → opdater indekset → spørg Claude → kontrollér kilderne.
