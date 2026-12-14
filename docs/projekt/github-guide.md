# GitHub-guide: Grundspor

**Kursus:** Anvendelse af kunstig intelligens (Vf26)  
**Målgruppe:** Studerende uden erfaring med GitHub  
**Bruges:** Fra gang 3 og resten af forløbet

Guiden holder sig til GitHubs webflade og GitHub Desktop. Du skal ikke bruge kommandolinjen. Branches, pull requests og Git i terminalen hører til det udvidede spor.

## Hvorfor GitHub på et AI-kursus?

- **Ét sted til projektet.** Opgaver, filer, prompts, SKILL-filer og kode ligger samme sted.
- **Agil tilgang.** Issues bruges som user stories og Projects som Kanban-board. Boardet dokumenterer din proces til eksamen.
- **Historik.** Du kan se, hvad du (eller en AI) har ændret, og gå tilbage til en tidligere version.
- **AI kan kobles på.** En AI-assistent kan læse dit repository, opsummere status og oprette opgaver.
- **Ikke kun for udviklere.** Alt, der er tekst (Markdown, prompts, politikker, dokumentation), kan versionsstyres.

## Ordliste

| Begreb | Betydning |
|---|---|
| Repository (repo) | En projektmappe på GitHub med filer og historik |
| Commit | Et gemt øjebliksbillede af en ændring med en kort beskrivelse |
| README.md | Forsiden i et repository, skrevet i Markdown |
| Markdown | Simpelt tekstformat med `#` til overskrifter og `-` til punkter |
| Issue | En opgave, en fejl eller en user story |
| Label | Et mærke på et issue, fx `user story` eller `fejl` |
| Project | Et board, hvor issues flyttes mellem kolonner |
| Privat / offentlig | Hvem der kan se dit repository |
| Pages | GitHubs gratis hosting af simple websider |
| Token | En adgangsnøgle, som giver et program adgang til din GitHub-konto |

---

## Trin 1: Opret konto (før gang 3)

1. Gå til github.com og opret en gratis konto. Brug gerne din private mail, så kontoen kan bruges efter kurset.
2. Slå to-faktor-godkendelse til under **Settings > Password and authentication**.
3. Upload eventuelt et profilbillede og skriv dit navn, så jeg kan genkende dig.

## Trin 2: Opret et repository til dit projekt (gang 3)

1. Klik **New repository**.
2. Giv det et kort navn, fx `ai-projekt-faq-bot`.
3. Vælg **Private**.
4. Sæt hak i **Add a README file**.
5. Klik **Create repository**.
6. Giv mig adgang under **Settings > Collaborators**.

### Forslag til mappestruktur

```
ai-projekt-faq-bot/
├── README.md          # Problem, løsning og hvordan den bruges
├── disposition.md     # Din eksamensdisposition
├── prompts/           # Prompts du bruger og forbedrer
├── skills/            # Dine SKILL-filer (gang 5)
├── data/              # Fiktive testdata, aldrig rigtige persondata
├── app/               # Kode, hvis du vibe-coder (gang 6)
└── docs/              # Noter, test og retrospektiver
```

Mapper oprettes i webfladen ved at skrive mappenavnet efterfulgt af `/` i feltet til filnavn under **Add file > Create new file**.

## Trin 3: Redigér og gem (commit) i browseren

1. Åbn en fil og klik på blyanten for at redigere.
2. Klik **Commit changes**.
3. Skriv en kort beskrivelse af, hvad du har ændret.

Gode commit-beskeder fortæller hvad og hvorfor:

| Dårlig | God |
|---|---|
| `opdatering` | `Tilføj eksempler til prompt for kategorisering af mails` |
| `fix` | `Ret skill, så beløb altid beregnes af script` |

Under **History** kan du se alle tidligere versioner og sammenligne dem.

## Trin 4: Issues som user stories (gang 3)

Opret et issue for hver user story under fanen **Issues > New issue**.

### Skabelon

```markdown
**User story**
Som <bruger> vil jeg <handling>, så <værdi>.

**Acceptkriterier**
- [ ] ...
- [ ] ...

**Test**
Hvordan ved vi, at den virker?
```

### Eksempel

```markdown
**User story**
Som lejer vil jeg kunne spørge om vaskeriets åbningstider, så jeg ikke skal ringe til administrationen.

**Acceptkriterier**
- [ ] Botten svarer korrekt på 5 forskellige formuleringer af spørgsmålet
- [ ] Botten henviser til afsnittet i husordenen
- [ ] Botten siger "det ved jeg ikke", hvis svaret ikke står i dokumenterne

**Test**
Kør de 5 spørgsmål og noter svarene i docs/test.md.
```

Brug labels som `user story`, `fejl`, `idé` og `sprint 1`.

## Trin 5: Kanban-board med GitHub Projects (gang 3-4)

1. Gå til fanen **Projects > New project** og vælg skabelonen **Board**.
2. Opret kolonnerne: **Backlog**, **Sprint**, **I gang**, **Test**, **Færdig**.
3. Tilføj dine issues til boardet.
4. Tilføj feltet **Iteration** og opret tre iterationer: Sprint 1 (gang 4-8, 15/2-15/3), Sprint 2 (gang 8-9, 15/3-30/3) og Sprint 3 (gang 9-11, 30/3-12/4).
5. Kobl projektet til dit repository.

Ved hver sprintreview viser du boardet: Hvad blev færdigt, hvad blev ikke, og hvorfor? Skriv retrospektivet som en fil i `docs/`.

## Trin 6: GitHub Desktop (gang 5-6)

Når du arbejder med filer på din egen computer, fx i OpenCode eller VS Code, bruger du GitHub Desktop til at synkronisere dem med GitHub.

1. Installér GitHub Desktop og log ind.
2. Vælg **Clone a repository** og hent dit projekt.
3. Når du har ændret filer, ser du ændringerne i GitHub Desktop.
4. Skriv en commit-besked og klik **Commit**, derefter **Push origin**.

Det er især nyttigt ved vibe coding: Commit hver gang noget virker. Går AI'en galt i byen, kan du kassere ændringerne og vende tilbage til sidste version, der virkede.

## Trin 7: Læg en app online med GitHub Pages (gang 6)

Bruges, hvis du har vibe-codet en simpel webapp (HTML, CSS og JavaScript).

1. Læg filerne i dit repository med `index.html` i roden eller i mappen `docs/`.
2. Gå til **Settings > Pages**.
3. Vælg branch `main` og mappen, og klik **Save**.
4. Efter et minut er appen online på `https://<brugernavn>.github.io/<repository>/`.

Bemærk: Med en gratis konto kræver Pages et offentligt repository. Læg derfor aldrig data, nøgler eller interne oplysninger i et repository, der bruges til Pages.

## Trin 8: Kobl en AI-assistent til GitHub (gang 6)

### A. Læseadgang i Claude eller ChatGPT (grundspor)

1. Find GitHub-forbindelsen i assistentens indstillinger og log ind med GitHub.
2. Giv adgang til dit projekt-repository og ikke til alle repositories.
3. Prøv at bede assistenten om at:
   - opsummere status ud fra dine issues
   - foreslå nye user stories ud fra din README
   - gennemgå din disposition og pege på huller

### B. GitHubs MCP-server (grundspor med vejledning, eller udvidet spor)

Med MCP-serveren kan en assistent ikke kun læse, men også oprette og ændre issues og filer.

1. Opret et **fine-grained personal access token** under **Settings > Developer settings**.
   - Giv kun adgang til dit projekt-repository.
   - Giv kun de rettigheder, øvelsen kræver, og start med læseadgang.
   - Sæt en udløbsdato, fx 30 dage.
2. Tilføj GitHub MCP-serveren i Claude Desktop eller OpenCode efter min vejledning.
3. Øvelse: Bed assistenten om at oprette tre issues ud fra en mødetekst og lægge dem i Backlog.

## Sikkerhed (gang 8)

- **Læg aldrig nøgler, tokens eller adgangskoder i et repository.** Heller ikke i et privat repository.
- **Brug fine-grained tokens** med adgang til ét repository, minimale rettigheder og en udløbsdato.
- **Tilbagekald tokens**, når øvelsen er slut, under **Settings > Developer settings**.
- **Giv en AI-agent læseadgang først.** Skriveadgang betyder, at en prompt injection i et issue i værste fald kan få agenten til at ændre eller slette indhold.
- **Ingen rigtige persondata** i repositories. Brug fiktive data.

## Diskussion: Datasuverænitet

GitHub er en amerikansk tjeneste ejet af Microsoft. Til diskussion i gang 7:

- Hvilke data er det i orden at lægge på GitHub, og hvilke er det ikke?
- **Codeberg** er en tysk nonprofit-tjeneste bygget på open source-systemet **Forgejo**, som også kan selvhostes. Hvornår giver det mening at vælge et europæisk eller selvhostet alternativ?

---

## Øvelser gang for gang

| Gang | Øvelse |
|---|---|
| 3 | Opret repository, README og de første 5 user stories som issues |
| 4 | Opret Kanban-board, tilføj iterationer og planlæg sprint 1 |
| 5 | Læg din første SKILL-fil i `skills/` og commit hver forbedring |
| 6 | Vibe-code med GitHub Desktop og commit undervejs. Kobl en AI-assistent til dit repository |
| 7 | Læg risikoklassifikationen af dit projekt i `docs/` |
| 8 | Sprintreview 1. Gennemgå dit repository for sikkerhed. Opret testplanen `docs/test.md` |
| 9 | Sprintreview 2. Testresultater i `docs/test.md`. Fund fra red-teaming hjemme som issues |
| 10 | Læg driftskortet i `docs/drift.md` |
| 10-11 | Gør README og disposition færdige. Repositoryet er en del af dit produkt til eksamen |
