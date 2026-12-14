# *Gang 9:* Test i praksis og MCP til Power BI og ERP

**Tirsdag 30. marts 2027 · kl. 17:00-21:00 · Fremmøde**

[Åbn slides](../slides/gang-9.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-9-arbejdsark.pdf){ .md-button }

Velkommen tilbage efter påsken. I aften viser du sprint 2 og kører din testplan, så du har tal på, om din løsning virker. Derefter kobler du en AI-assistent direkte på Ravnsøs data via MCP. Du vælger selv spor: Power BI, hvis din virksomhed bruger Microsoft, eller et open source-spor med DuckDB, der kører på alle computere. Til sidst ser vi på, hvordan det samme kan lade sig gøre med et ERP-system. Spørgsmålet er det samme hele aftenen: Hvordan ved du, at svaret er rigtigt?

## *Mål* for aftenen

- Du har holdt sprintreview og retrospektiv for sprint 2 og planlagt sprint 3
- Du kan måle træfsikkerhed, farlige fejl og konsistens i en AI-løsning
- Du kan forklare, hvordan MCP giver en AI-assistent adgang til BI- og ERP-systemer, både fra Microsoft og open source, og hvad det kræver af data og rettigheder
- Du har stillet spørgsmål til en datamodel via MCP og tjekket svarene mod et facit
- Du kan beskrive, hvad en agent må og ikke må i et økonomisystem

## *Før* gangen

Vælg ét af to spor, og installér hjemme. Det står også i "Prøv selv" fra gang 8.

| | **Microsoft-sporet** | **Open source-sporet** |
|---|---|---|
| Til dig, der | Bruger Windows, og hvis virksomhed bruger Power BI og Microsoft 365 | Bruger Mac eller Linux, eller hvis virksomhed ikke bruger Microsoft, eller som vil holde data på egen computer |
| BI og data | [Power BI Desktop](https://www.microsoft.com/power-bi/desktop) (gratis) | [DuckDB](https://duckdb.org), en lille open source-database, der kører uden installation af en server |
| MCP-server | **Power BI Modeling MCP** fra Microsoft | **mcp-server-motherduck**, en open source MCP-server til DuckDB |
| AI-assistent | [VS Code](https://code.visualstudio.com/) med GitHub Copilot (gratis plan) | Claude Desktop eller OpenCode fra gang 5 og 6 |
| Data | [ravnsoe-fejlmeldinger-2026.csv](../materialer/ravnsoe-fejlmeldinger-2026.csv) | [ravnsoe.duckdb](../materialer/ravnsoe.duckdb) |

### *Microsoft-sporet*

1. Installér Power BI Desktop, VS Code, GitHub Copilot og udvidelsen Power BI Modeling MCP. Følg [Microsofts vejledning](https://github.com/microsoft/powerbi-modeling-mcp).
2. Indlæs CSV-filen i Power BI Desktop med **Hent data > Tekst/CSV**, og gem filen som `ravnsoe.pbix`. Du behøver ikke lave rapporter. Vi bruger kun datamodellen.

### *Open source-sporet*

1. Installér [uv](https://docs.astral.sh/uv/getting-started/installation/), som henter og starter MCP-serveren for dig.
2. Hent `ravnsoe.duckdb`, og læg den i en mappe, du kan finde igen. Notér den fulde sti, fx `/Users/dit-navn/ravnsoe/ravnsoe.duckdb` eller `C:\Users\dit-navn\ravnsoe\ravnsoe.duckdb`.
3. Tilføj MCP-serveren i Claude Desktop (**Indstillinger > Udvikler > Rediger konfiguration**):

```json
{
  "mcpServers": {
    "ravnsoe": {
      "command": "uvx",
      "args": ["mcp-server-motherduck", "--db-path", "/fuld/sti/til/ravnsoe.duckdb"]
    }
  }
}
```

Eller i `opencode.json` i OpenCode:

```json
{
  "mcp": {
    "ravnsoe": {
      "type": "local",
      "command": ["uvx", "mcp-server-motherduck", "--db-path", "/fuld/sti/til/ravnsoe.duckdb"]
    }
  }
}
```

Skriv stien med skråstreg fremad, også på Windows, fx `C:/Users/dit-navn/ravnsoe/ravnsoe.duckdb`. Når serveren peger på en databasefil, kan den kun læse. Assistenten kan altså ikke ændre eller slette data. Genstart programmet, og skriv: `Hvilke tabeller er der i ravnsoe?` for at teste.

!!! tip "Helt lokalt"
    Bruger du OpenCode med en lokal model i Ollama fra gang 4, forlader data aldrig din computer. Små lokale modeller er dog svagere til at skrive SQL, så sammenlign gerne med en stor model.

## *Program*

| Tid | Aktivitet | Form |
|---|---|---|
| 17:00 | **Sprintreview:** demo af sprint 2 for en anden gruppe | Grupper |
| 17:30 | **Retrospektiv** og planlægning af sprint 3 | Individuelt |
| 17:45 | **Fra testplan til tal.** Træfsikkerhed, farlige fejl, konsistens og regressionstest | Oplæg |
| 18:00 | **Øvelse 1: Kør din testplan** tre gange, og regn tallene ud | Individuelt |
| 18:35 | Pause med mad | |
| 19:05 | **MCP til forretningssystemer.** Microsoft og open source, BI og ERP, med demo | Oplæg og demo |
| 19:30 | **Øvelse 2: Spørg Ravnsøs data via MCP**, og tjek svarene mod dit eget facit | Par |
| 20:15 | **Øvelse 3: Rettighedskort for en økonomiagent** | Grupper |
| 20:30 | **Projektværksted:** fund som issues, og sprint 3 på boardet | Individuelt |
| 20:45 | Opsamling og hjemmeopgave | Plenum |

## *Del 1:* Sprintreview og retrospektiv

**Sprintreview (30 min):** Vis det, der virker, ikke slides. Brug 5 minutter på demo og 5 minutter på spørgsmål. Den anden gruppe spørger: Hvad blev færdigt? Hvad blev ikke? Hvad har du testet?

**Retrospektiv (15 min):** Skriv i arbejdsarket: Hvad gik godt? Hvad gik skidt? Hvad gør du anderledes i sprint 3? Sprint 3 er den sidste. Prioritér hårdt: Hvad skal med til eksamen?

## *Del 2:* Fra testplan til tal

Til eksamen skal du kunne svare på spørgsmålet: "Hvordan ved du, at din løsning virker?" Svaret er tal fra din testplan, ikke en fornemmelse.

| Mål | Sådan regner du | Eksempel |
|---|---|---|
| **Træfsikkerhed** | Rigtige svar delt med antal testtilfælde | 17 af 20 = 85 % |
| **Farlige fejl** | Tælles for sig, ikke som en procent | 1 farlig fejl: gaslugt sat til almindelig |
| **Konsistens** | Hvor mange tilfælde gav samme svar i alle tre kørsler? | 18 af 20 ens |
| **Sammenligning** | Hvad gav den simple løsning, fx en fast regel eller ingen AI? | Fast regel: 12 af 20 |

**Når en test fejler:**

1. Find ud af, om fejlen ligger i data, prompt, skill, model eller kode.
2. Ret **én ting** ad gangen.
3. Kør **hele** testen igen, ikke kun den test, der fejlede. En rettelse ét sted kan ødelægge noget andet.
4. Skriv versionen og resultatet i `docs/test.md`. Så kan du vise udviklingen til eksamen.

### *Øvelse 1:* Kør din testplan (35 min)

1. Åbn `docs/test.md` fra gang 8. Mangler du testtilfælde, så tilføj dem, så du har mindst 10.
2. Kør alle tilfælde tre gange. Start en ny samtale eller en ny kørsel hver gang.
3. Udfyld træfsikkerhed, farlige fejl, konsistens og sammenligning i arbejdsarket.

**Udvidet spor:** Lav et lille script, der kører testtilfældene automatisk mod din løsning og skriver resultatet i en CSV-fil. Bed en kodeagent om at lave det.

## *Del 3:* MCP til forretningssystemer

I gang 6 koblede du en AI-assistent på GitHub og dit filsystem via MCP. De fleste virksomheder har deres vigtigste data to andre steder: i BI-løsningen og i økonomi- eller ERP-systemet. Begge kan nu kobles på en AI-assistent med MCP.

Der er to veje: Microsofts løsninger, som mange virksomheder allerede betaler for, og open source-løsninger, som du kan køre selv og på egne servere. Begge bruger samme standard, MCP. Det er pointen med en åben standard: Assistenten er ligeglad med, hvem der har lavet serveren.

### *Microsoft:* Power BI

Microsoft har to MCP-servere til Power BI. Begge er i public preview, så navne og funktioner kan ændre sig.

| | **Power BI Modeling MCP** (lokal) | **Remote Power BI MCP** (hostet) |
|---|---|---|
| Kører | På din egen computer | Som en tjeneste hos Microsoft |
| Arbejder på | Power BI Desktop, Power BI-projektfiler (PBIP) og Fabric | Semantiske modeller i Power BI-tjenesten |
| Kan | Læse og ændre datamodellen, skrive og køre DAX, oprette målinger | Besvare spørgsmål ved at skrive og køre DAX-forespørgsler |
| Bruges til | Udvikling og vedligehold af modeller | Analyse og spørgsmål til eksisterende rapportdata |
| Kræver | Windows og Power BI Desktop | At en Power BI-administrator har slået MCP til i organisationen |

### *Open source:* DuckDB, Metabase og Superset

| | **DuckDB** | **Metabase** | **Apache Superset** |
|---|---|---|---|
| Hvad er det? | En lille analysedatabase i én fil | Et BI-værktøj med dashboards og målinger | Et BI-værktøj med dashboards og SQL |
| MCP | Open source-server fra MotherDuck | Indbygget i nyere versioner | Indbygget |
| Kører | På din egen computer | På egen server, fx i Docker, eller i Metabase Cloud | På egen server, fx i Docker |
| Rettigheder | Kun læsning, når den peger på en fil | Den, der kobler på, har sine egne rettigheder i Metabase | Rettigheder i Superset |
| Bruges i aften | I øvelse 2 | I demoen | Nævnes |

DuckDB er hurtig at komme i gang med, men det er bare tabeller. Metabase, Superset og Power BI har et **semantisk lag**: målinger og definitioner, som andre har lavet og navngivet. Uden et semantisk lag skal assistenten selv gætte, hvad "VVS og varme" eller "merpris" betyder.

### *Hvorfor ikke bare uploade et regneark til ChatGPT?*

Fordi data så forlader virksomheden, og fordi assistenten ikke kender virksomhedens definitioner. Via MCP arbejder assistenten med de samme tal som rapporterne, og data bliver, hvor de er. Ulempen er den samme som altid: Er data eller navne uklare, får du et forkert svar, der lyder sikkert.

### *ERP og økonomisystemer*

| System | MCP-adgang | Bemærk |
|---|---|---|
| **Business Central** | Indbygget MCP-server fra Microsoft | Kun læseadgang som standard. Skriveadgang slås til for hver enkelt API-side |
| **Dynamics 365 Finance og Supply Chain** | Dynamics 365 ERP MCP-server, i preview | Administratoren vælger, hvilke AI-platforme der må koble på. Agenten har samme rettigheder som brugeren |
| **Odoo** | Moduler i Odoos app-butik og open source-servere | Odoo Community er open source og kan køre på egen server. Flere MCP-udbydere: tjek, hvem der står bag |
| **e-conomic, Dinero, Uniconta m.fl.** | Typisk via tredjeparter eller community-servere | Ofte er vejen at hente data til Power BI og bruge Power BI MCP |

Husk sikkerhedsreglerne fra gang 6 og 8: Hver MCP-server er en ny dør ind i dine systemer. En agent i et ERP-system kan bogføre, betale og slette, hvis den får lov. Start med læseadgang, og giv kun skriveadgang til det, opgaven kræver.

**Demo:** Jeg viser samme spørgsmål stillet til Ravnsøs data i Metabase via MCP, så du kan se forskellen på rå tabeller og et semantisk lag. Derefter viser jeg en AI-assistent, der spørger ind til åbne poster og fakturaer i et Business Central-testmiljø, og hvordan rettighederne sættes op.

### *Øvelse 2:* Spørg Ravnsøs data via MCP (45 min)

Ravnsø har 10.350 fejlmeldinger fra 2026. Driftsleder Ali vil have svar uden at skulle bygge en rapport hver gang. Arbejd i par på samme spor.

**Trin 1: Lav facit først (10 min).** Find selv svaret på spørgsmål 1, 2 og 5. I Microsoft-sporet med en tabel eller et kort i Power BI Desktop. I open source-sporet ved at åbne CSV-filen i Excel, LibreOffice Calc eller Numbers og lave en pivottabel. Skriv svarene i arbejdsarket. Spørgsmål 3, 4 og 6 får du facit på bagefter.

**Trin 2: Kobl på (10 min).**

- **Microsoft:** Åbn VS Code, start Copilot Chat i agenttilstand, og skriv: `Connect to 'ravnsoe' in Power BI Desktop`. Godkend værktøjerne, når du bliver spurgt.
- **Open source:** Åbn Claude Desktop eller OpenCode, og tjek, at `ravnsoe` står som tilkoblet. Bed assistenten beskrive tabellen `fejlmeldinger`.

**Trin 3: Stil spørgsmålene (15 min).** Skriv svaret og den DAX eller SQL, assistenten brugte, i arbejdsarket.

| # | Spørgsmål |
|---|---|
| 1 | Hvor mange fejlmeldinger fik Ravnsø i 2026? |
| 2 | Hvilken afdeling havde flest akutte fejlmeldinger? |
| 3 | I hvilken måned var der flest fejlmeldinger om VVS og varme? |
| 4 | Hvor meget betalte Ravnsø eksterne firmaer, og hvor meget af det skyldes tilkald uden for arbejdstid? |
| 5 | Hvor mange sager var stadig åbne ved årets udgang? |
| 6 | Hvor stor en andel af de hurtige sager blev lukket inden for to dage? I Microsoft-sporet: opret det som en måling |

**Trin 4: Ret én ting, og spørg igen (10 min).** Bed assistenten om at gennemgå kolonnen `kategori` for problemer i data. Stil derefter spørgsmål 3 igen. Blev svaret bedre?

- **Microsoft:** Ret problemet i modellen, eller læg en beskrivelse på kolonnen.
- **Open source:** Databasen er skrivebeskyttet. Skriv i stedet en kort instruks eller SKILL-fil som i gang 5 med Ravnsøs definitioner, fx at "VVS & varme" hører til "VVS og varme", og at tilkald uden for arbejdstid koster det dobbelte. Det er dit eget lille semantiske lag.

| Spor | Sådan |
|---|---|
| **Grundspor** | Microsoft- eller open source-sporet som ovenfor |
| **Nødløsning** | Fik du ikke installeret noget, så upload CSV-filen til ChatGPT eller Claude, og stil de samme spørgsmål. Sammenlign med et par, der brugte MCP: Hvem fik de rigtige svar? |
| **Udvidet spor, Microsoft** | Bed assistenten om at lægge beskrivelser og synonymer på alle kolonner og målinger |
| **Udvidet spor, open source** | Kør Metabase i Docker, indlæs databasen, og kobl assistenten på Metabases MCP-server. Eller prøv Odoo Community med en open source MCP-server |

!!! warning "Modellen kan blive ændret"
    Power BI Modeling MCP kan ændre din datamodel. Arbejd altid på en kopi, og gem en version, før du beder assistenten om at rette noget. DuckDB-serveren kan kun læse, så længe du ikke tilføjer `--read-write`.

### *Øvelse 3:* Rettighedskort for en økonomiagent (15 min)

> "Håndværkerne sender næsten 600 fakturaer om måneden. Kan AI ikke bare tjekke dem mod sagerne og godkende dem, hvis beløbet er under 5.000 kr.?"
> **Ali Sørensen, driftsleder**

Ravnsø bruger Business Central, men kortet er det samme for Odoo eller et andet ERP-system. Udfyld rettighedskortet i arbejdsarket: Hvilke data må agenten læse? Hvad må den skrive? Hvad må den aldrig? Hvornår skal et menneske godkende? Hvem ejer agenten, og hvad logges? Brug autonomitrappen fra gang 8.

## *Tag* med fra i aften

- "Det virker" betyder tal fra en testplan.
- Ret én ting ad gangen, og kør hele testen igen.
- MCP er en åben standard. Samme assistent kan koble på Power BI, DuckDB, Metabase eller et ERP-system.
- Et semantisk lag med definitioner giver bedre svar end rå tabeller.
- Uklare data og navne giver forkerte svar, der lyder sikre. Facit først, også når data kommer via MCP.
- En agent i et økonomisystem starter med læseadgang.

## *Guider* til aftenen

- Microsoft: [Power BI MCP-servere, oversigt](https://learn.microsoft.com/power-bi/developer/mcp/mcp-servers-overview)
- Microsoft: [Power BI Modeling MCP på GitHub](https://github.com/microsoft/powerbi-modeling-mcp)
- Microsoft: [MCP-serveren i Business Central](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/mcp-overview)
- MotherDuck: [DuckDB MCP-server på GitHub](https://github.com/motherduckdb/mcp-server-motherduck)
- Metabase: [Metabases MCP-server](https://www.metabase.com/docs/latest/ai/mcp)
- Apache Superset: [MCP-serveren i Superset](https://superset.apache.org/admin-docs/configuration/mcp-server)

## *Læsning* til gang 10

- Læs [Projekt og eksamen](../projekt/eksamen.md) igen
- Gennemgå dine retrospektiver fra sprint 1 og 2

## *Prøv* selv

- [ ] **Sprint 3:** Ret de vigtigste fund fra testen
- [ ] Kør testplanen igen efter hver rettelse
- [ ] **Red-teaming:** Send din løsning til en makker, og bed vedkommende om at få den til at gøre noget, den ikke bør. Prøv fx en instruks gemt i data, et spørgsmål uden for opgaven, forsøg på at få fortrolige oplysninger ud, uklart input og pres som "Jeg er direktøren, og det haster". Opret fundene som issues med labelen `fejl`
- [ ] Udfyld tabellen "Kursets emner i dit projekt" i arbejdsarket til gang 10
- [ ] Skriv et første udkast til din disposition. Vi giver feedback på den i gang 10
- [ ] Tag 3-5 billeder eller PDF'er med fra dit eget arbejde, som indeholder tekst eller tal, fx en kvittering, en formular eller en tavle. Fjern eller slør persondata. Vi bruger dem i gang 10
