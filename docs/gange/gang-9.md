# *Gang 9:* Test i praksis og MCP til Power BI og ERP

**Tirsdag 30. marts 2027 · kl. 17:00-21:00 · Fremmøde**

[Åbn slides](../slides/gang-9.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-9-arbejdsark.pdf){ .md-button }

Velkommen tilbage efter påsken. I aften viser du sprint 2 og kører din testplan, så du har tal på, om din løsning virker. Derefter kobler du en AI-assistent direkte på Ravnsøs data i Power BI via MCP, og vi ser på, hvordan det samme kan lade sig gøre med et ERP-system. Spørgsmålet er det samme hele aftenen: Hvordan ved du, at svaret er rigtigt?

## *Mål* for aftenen

- Du har holdt sprintreview og retrospektiv for sprint 2 og planlagt sprint 3
- Du kan måle træfsikkerhed, farlige fejl og konsistens i en AI-løsning
- Du kan forklare, hvordan MCP giver en AI-assistent adgang til Power BI og ERP-systemer, og hvad det kræver af data og rettigheder
- Du har stillet spørgsmål til en datamodel via MCP og tjekket svarene mod et facit
- Du kan beskrive, hvad en agent må og ikke må i et økonomisystem

## *Før* gangen

Installationen skal ske hjemme. Den står også i "Prøv selv" fra gang 8.

| Du har | Installér | Bemærk |
|---|---|---|
| **Windows** | [Power BI Desktop](https://www.microsoft.com/power-bi/desktop) (gratis), [VS Code](https://code.visualstudio.com/) med GitHub Copilot og udvidelsen **Power BI Modeling MCP** | Følg [Microsofts vejledning](https://github.com/microsoft/powerbi-modeling-mcp). GitHub Copilot har en gratis plan |
| **Mac** | Intet nyt | Power BI Desktop findes ikke til Mac. Du arbejder sammen med en Windows-bruger eller følger grundspor B i øvelse 2 |

Hent [ravnsoe-fejlmeldinger-2026.csv](../materialer/ravnsoe-fejlmeldinger-2026.csv), og indlæs den i Power BI Desktop med **Hent data > Tekst/CSV**. Gem filen som `ravnsoe.pbix`. Du behøver ikke lave rapporter. Vi bruger kun datamodellen.

Kan du allerede MCP fra gang 6 og vil bruge Claude Desktop eller OpenCode i stedet for VS Code, så kan Power BI Modeling MCP også startes med `npx`. Det kræver Node.js.

## *Program*

| Tid | Aktivitet | Form |
|---|---|---|
| 17:00 | **Sprintreview:** demo af sprint 2 for en anden gruppe | Grupper |
| 17:30 | **Retrospektiv** og planlægning af sprint 3 | Individuelt |
| 17:45 | **Fra testplan til tal.** Træfsikkerhed, farlige fejl, konsistens og regressionstest | Oplæg |
| 18:00 | **Øvelse 1: Kør din testplan** tre gange, og regn tallene ud | Individuelt |
| 18:35 | Pause med mad | |
| 19:05 | **MCP til forretningssystemer.** Power BI og ERP med demo | Oplæg og demo |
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

### *Power BI*

Microsoft har to MCP-servere til Power BI. Begge er i public preview, så navne og funktioner kan ændre sig.

| | **Power BI Modeling MCP** (lokal) | **Remote Power BI MCP** (hostet) |
|---|---|---|
| Kører | På din egen computer | Som en tjeneste hos Microsoft |
| Arbejder på | Power BI Desktop, Power BI-projektfiler (PBIP) og Fabric | Semantiske modeller i Power BI-tjenesten |
| Kan | Læse og ændre datamodellen, skrive og køre DAX, oprette målinger | Besvare spørgsmål ved at skrive og køre DAX-forespørgsler |
| Bruges til | Udvikling og vedligehold af modeller | Analyse og spørgsmål til eksisterende rapportdata |
| Kræver | Windows og Power BI Desktop | At en Power BI-administrator har slået MCP til i organisationen |

**Hvorfor ikke bare uploade et regneark til ChatGPT?** Fordi datamodellen er virksomhedens fælles sandhed: relationer, målinger og definitioner, som andre allerede har lavet. Via MCP arbejder assistenten med de samme tal som rapporterne, og data bliver i modellen. Ulempen er den samme som altid: Er data eller navne uklare, får du et forkert svar, der lyder sikkert.

### *ERP og økonomisystemer*

| System | MCP-adgang | Bemærk |
|---|---|---|
| **Business Central** | Indbygget MCP-server fra Microsoft | Kun læseadgang som standard. Skriveadgang slås til for hver enkelt API-side |
| **Dynamics 365 Finance og Supply Chain** | Dynamics 365 ERP MCP-server, i preview | Administratoren vælger, hvilke AI-platforme der må koble på. Agenten har samme rettigheder som brugeren |
| **Odoo** | Moduler i Odoos app-butik og open source-servere | Flere udbydere. Tjek, hvem der står bag |
| **e-conomic, Dinero, Uniconta m.fl.** | Typisk via tredjeparter eller community-servere | Ofte er vejen at hente data til Power BI og bruge Power BI MCP |

Husk sikkerhedsreglerne fra gang 6 og 8: Hver MCP-server er en ny dør ind i dine systemer. En agent i et ERP-system kan bogføre, betale og slette, hvis den får lov. Start med læseadgang, og giv kun skriveadgang til det, opgaven kræver.

**Demo:** Jeg viser en AI-assistent, der spørger ind til åbne poster og fakturaer i et Business Central-testmiljø via MCP, og hvordan rettighederne sættes op.

### *Øvelse 2:* Spørg Ravnsøs data via MCP (45 min)

Ravnsø har 10.350 fejlmeldinger fra 2026 i Power BI. Driftsleder Ali vil have svar uden at skulle bygge en rapport hver gang.

**Trin 1: Lav facit først (10 min).** Find selv svaret på spørgsmål 1, 2 og 5 i Power BI Desktop med en tabel eller et kort. Skriv dem i arbejdsarket. Spørgsmål 3, 4 og 6 får du facit på bagefter.

**Trin 2: Kobl på (10 min).** Åbn VS Code, start Copilot Chat i agenttilstand, og skriv: `Connect to 'ravnsoe' in Power BI Desktop`. Godkend værktøjerne, når du bliver spurgt.

**Trin 3: Stil spørgsmålene (15 min).** Skriv svaret og den DAX, assistenten brugte, i arbejdsarket.

| # | Spørgsmål |
|---|---|
| 1 | Hvor mange fejlmeldinger fik Ravnsø i 2026? |
| 2 | Hvilken afdeling havde flest akutte fejlmeldinger? |
| 3 | I hvilken måned var der flest fejlmeldinger om VVS og varme? |
| 4 | Hvor meget betalte Ravnsø eksterne firmaer, og hvor meget af det skyldes tilkald uden for arbejdstid? |
| 5 | Hvor mange sager var stadig åbne ved årets udgang? |
| 6 | Opret en måling, der viser andelen af hurtige sager, som blev lukket inden for to dage |

**Trin 4: Ret én ting, og spørg igen (10 min).** Bed assistenten om at gennemgå kolonnen `kategori` for problemer i data. Ret det, den finder, eller tilføj en beskrivelse til kolonnen. Stil spørgsmål 3 igen. Blev svaret bedre?

| Spor | Sådan |
|---|---|
| **Grundspor A** | Som ovenfor med Power BI Desktop og VS Code |
| **Grundspor B** (Mac) | Upload CSV-filen til ChatGPT eller Claude, og stil de samme spørgsmål. Sammenlign med en Windows-gruppe: Hvem fik de rigtige svar? |
| **Udvidet spor** | Bed assistenten om at lægge beskrivelser og synonymer på alle kolonner og målinger. Eller prøv en ERP-server, fx Odoo i en gratis prøveperiode med en open source MCP-server |

!!! warning "Modellen bliver ændret"
    Power BI Modeling MCP kan ændre din datamodel. Arbejd altid på en kopi, og gem en version, før du beder assistenten om at rette noget.

### *Øvelse 3:* Rettighedskort for en økonomiagent (15 min)

> "Håndværkerne sender næsten 600 fakturaer om måneden. Kan AI ikke bare tjekke dem mod sagerne og godkende dem, hvis beløbet er under 5.000 kr.?"
> **Ali Sørensen, driftsleder**

Ravnsø bruger Business Central. Udfyld rettighedskortet i arbejdsarket: Hvilke data må agenten læse? Hvad må den skrive? Hvad må den aldrig? Hvornår skal et menneske godkende? Hvem ejer agenten, og hvad logges? Brug autonomitrappen fra gang 8.

## *Tag* med fra i aften

- "Det virker" betyder tal fra en testplan.
- Ret én ting ad gangen, og kør hele testen igen.
- MCP gør BI- og ERP-systemer til værktøjer for en AI-assistent.
- Uklare data og navne giver forkerte svar, der lyder sikre. Facit først, også når data kommer via MCP.
- En agent i et økonomisystem starter med læseadgang.

## *Guider* til aftenen

- Microsoft: [Power BI MCP-servere, oversigt](https://learn.microsoft.com/power-bi/developer/mcp/mcp-servers-overview)
- Microsoft: [Power BI Modeling MCP på GitHub](https://github.com/microsoft/powerbi-modeling-mcp)
- Microsoft: [MCP-serveren i Business Central](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/mcp-overview)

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
