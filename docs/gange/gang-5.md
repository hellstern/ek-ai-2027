# *Gang 5:* Vibe coding og MCP

[Åbn slides](../slides/gang-5.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-5-arbejdsark.pdf){ .md-button }

I dag bygger du et lille værktøj ved at beskrive det. Du skriver testene, før du bygger, lader en anden teste din app og skriver et ærligt svar til kunden om, hvad der mangler, før den kan bruges. Om eftermiddagen kobler du en AI-assistent til data og systemer med MCP.

## *Mål* for dagen

- Du kan forklare, hvad vibe coding er, hvad det ændrer, og hvor grænserne går
- Du kan skrive krav og test, før du bygger
- Du har bygget og testet en lille app og kan forklare, hvad den mangler før drift
- Du kan forklare MCP: host, klient, server, værktøjer og ressourcer
- Du har koblet en AI-assistent til en MCP-server
- Du har holdt sprintreview og retrospektiv for sprint 2

## *Program*

| Tid | Aktivitet | Form |
|---|---|---|
| 09:00 | **Sprintreview:** demo af sprint 2 for en anden gruppe | Grupper |
| 09:30 | **Retrospektiv** og planlægning af sprint 3 | Individuelt |
| 09:45 | **Vibe coding.** Hvad det er, hvad det ændrer, og hvor grænsen går | Oplæg |
| 10:05 | **Øvelse 1: Skriv testene først.** Kravene til Ravnsøs flyttesyn og forventet resultat | Par |
| 10:20 | **Øvelse 2: Byg flyttesynet** | Par |
| 11:00 | Pause | |
| 11:10 | **Øvelse 3: Byt app, og test den** | To par sammen |
| 11:30 | **Øvelse 4: Svaret til kunden.** Fra prototype til drift | Par |
| 11:50 | Fælles: hvad fandt I? | Plenum |
| 12:00 | Frokost | |
| 12:30 | **MCP.** Stikkontakten mellem AI og systemer | Oplæg og demo |
| 12:55 | **Øvelse 5: Kobl en MCP-server på** | Individuelt |
| 13:35 | Pause | |
| 13:45 | **Øvelse 6: Byg videre.** Udvidet spor: egen MCP-server. Grundspor: Claude Code eller Obsidian med RAG og MCP | Individuelt |
| 14:20 | **Projektværksted:** Kan dit projekt bruge en app eller MCP? | Individuelt |
| 14:45 | Opsamling og hjemmeopgave | Plenum |

## *Del 1:* Vibe coding

Vibe coding betyder, at du laver software ved at beskrive, hvad du vil have, i almindeligt sprog. En AI skriver koden, du afprøver resultatet og beder om rettelser, indtil det virker. Udtrykket blev brugt første gang af Andrej Karpathy i februar 2025.

**Det ændrer:** Prototyper på timer i stedet for uger. Fagpersoner kan selv bygge små værktøjer. Kravspecifikationer kan blive til noget, man kan klikke på.

**Grænsen:** En prototype mangler login og adgangsstyring, rigtige data med styr på GDPR, drift, backup og en ejer. Det er ofte det meste af arbejdet.

| Værktøj | Bedst til |
|---|---|
| [Claude](https://claude.ai) | Små apps direkte i chatten som artifact |
| [Lovable](https://lovable.dev) | Hele webapps i browseren, kan publiceres med ét klik |
| [OpenCode](https://opencode.ai) | Kode på din egen computer med en agent |
| [Claude Code](https://claude.com/claude-code) | Kode på din egen computer. Se [guiden om API-nøgle](../guider/claude-code-api-noegle.md) |

Læs mere i guiden [Vibe coding](../guider/vibe-coding.md).

!!! note "Kundens ønske"
    "Mine varmemestre udfylder flyttesyn på papir, og jeg taster det ind bagefter. Kan I ikke lave en app til det? Med AI tager det vel en eftermiddag."
    **Ali Sørensen, driftsleder, Ravnsø Boligservice (fiktiv)**

Når en beboer flytter, går varmemesteren lejligheden igennem rum for rum og noterer, hvad der er i orden, og hvad der skal udbedres.

| # | Krav |
|---|---|
| 1 | Varmemesteren skriver adresse, dato og sit eget navn øverst |
| 2 | Der er fem rum: entré, køkken, stue, værelse og bad. Varmemesteren kan tilføje et rum |
| 3 | Hvert rum har fire punkter: vægge, gulv, lofter og inventar |
| 4 | Hvert punkt får én af tre vurderinger: i orden, skal udbedres eller mangler |
| 5 | Ved "skal udbedres" og "mangler" skal der skrives en note |
| 6 | Nederst står en opsummering: antal punkter i hver vurdering og en liste over alt, der skal udbedres, med rum og note |
| 7 | Appen kan bruges på en telefon |
| 8 | Opsummeringen kan kopieres som tekst, så den kan sættes ind i en mail |

### *Øvelse 1:* Skriv testene først (15 min)

Udfyld kolonnen **Forventet** i testarket i arbejdsarket for test 1-4, før du åbner et AI-værktøj. Bliv enige i parret.

| # | Test |
|---|---|
| 1 | Udfyld alle fem rum med "i orden" |
| 2 | Sæt tre punkter til "skal udbedres" og to til "mangler" i tre forskellige rum. Stemmer tallene og listen i opsummeringen? |
| 3 | Vælg "skal udbedres" uden at skrive en note |
| 4 | Tilføj et sjette rum, og giv det en bemærkning |
| 5 | Skriv en note på 300 tegn med æ, ø og å |
| 6 | Lad adressen stå tom, og se på opsummeringen |
| 7 | Genindlæs siden midt i et syn. Hvad er der tilbage? |
| 8 | Åbn appen i et smalt vindue, som på en telefon, og kopiér opsummeringen |

### *Øvelse 2:* Byg flyttesynet (40 min)

| Spor | Værktøj |
|---|---|
| **Grundspor** | Claude (artifact) eller [Lovable](https://lovable.dev) |
| **Udvidet spor** | OpenCode eller Claude Code på din egen computer, med commits i dit repository |

1. Start en ny samtale, og brug startprompten. Ret den til.
2. Afprøv appen. Ret én ting ad gangen. Beskriv hver fejl sådan: *det gjorde jeg, det skete der, det skulle der ske*.
3. Start med krav 1-6. Tag krav 7 og 8, hvis der er tid.
4. Gem linket til den version, du er tilfreds med.

```text
Du skal bygge en lille webapp i én fil, som kører i browseren uden server.

Brugeren er en varmemester i et boligselskab, der laver flyttesyn på sin telefon.

Krav:
[indsæt de otte krav]

Regler:
- Dansk tekst i hele appen.
- Ingen login, og ingen data sendes nogen steder hen.
- Spørg mig, hvis et krav er uklart, før du bygger.
- Skriv til sidst tre ting, du har antaget, som ikke står i kravene.
```

Brug kun opdigtede navne og adresser i appen.

### *Øvelse 3:* Byt app, og test den (20 min)

1. Sæt jer sammen med et andet par, og byt links.
2. Kør test 1-8 på det andet pars app. Skriv, hvad der faktisk skete.
3. Find én fejl mere, som ikke står i testarket. Tænk på en varmemester med kolde fingre og dårligt net.
4. Giv det andet par tre linjer: hvad virker, hvad fejler, og hvad er uklart.

### *Øvelse 4:* Svaret til kunden (20 min)

Ali har set appen virke og vil give den til alle varmemestre på mandag. Skriv tre linjer til ham:

1. Hvad kan prototypen, og hvad har I testet?
2. Hvilke tre ting skal være på plads, før varmemestrene bruger den på rigtige syn?
3. Hvad anbefaler I som næste skridt?

Brug de seks spørgsmål: **data, sikkerhed, ansvar, sammenhæng med andre systemer, ejerskab og dokumentation**.

## *Del 2:* MCP

**Model Context Protocol (MCP)** er en åben standard for, hvordan en AI-assistent får adgang til værktøjer og data. Tænk på det som en stikkontakt: én standard, mange apparater.

| Begreb | Forklaring | Eksempel |
|---|---|---|
| **Host** | Programmet, du arbejder i | Claude Desktop, OpenCode, VS Code |
| **Klient** | Forbindelsen i hosten til én server | Én pr. server |
| **Server** | Et lille program, der giver adgang til et system | Filsystem, GitHub, database |
| **Værktøjer** | Handlinger, serveren tilbyder | `opret_issue`, `læs_fil` |
| **Ressourcer** | Data, serveren kan give | Filer, tabeller, dokumenter |

**Sikkerhed:** Hver MCP-server er en ny dør ind i dine systemer. Giv kun de rettigheder, opgaven kræver, start med læseadgang, og husk, at tekst, som serveren henter, kan indeholde skjulte instrukser.

### *Øvelse 5:* Kobl en MCP-server på (40 min)

Vælg én:

| Mulighed | Hvad du får | Vejledning |
|---|---|---|
| **GitHub** | Assistenten kan læse og oprette issues i dit repository | [GitHub-guide, trin 8](../projekt/github-guide.md) |
| **Filsystem** | Assistenten kan læse filer i én mappe, du vælger | [MCP-servere](https://github.com/modelcontextprotocol/servers) |
| **Obsidian-noter** | Lokal RAG på dine noter via MCP | [Brug dine Obsidian-noter med AI](../guider/obsidian-og-ai.md) |

**Test med GitHub:** Bed assistenten om at oprette tre issues ud fra denne mødetekst og lægge dem i Backlog:

```text
Møde med Ali, driften. Beslutninger: Flyttesynet skal kunne gemme
et billede pr. punkt. Opsummeringen skal også kunne sendes som PDF.
Vi skal finde ud af, hvem der ejer appen, når den er i drift.
```

Bed derefter assistenten om at opsummere status i dit repository ud fra dine issues.

### *Øvelse 6:* Byg videre (35 min)

| Spor | Opgave |
|---|---|
| **Grundspor** | Kom i gang med Claude Code via [API-nøgle](../guider/claude-code-api-noegle.md), og bed den forklare koden i din flyttesyn-app linje for linje |
| **Grundspor** | Sæt [Obsidian-noter med AI](../guider/obsidian-og-ai.md) op, hvis du ikke gjorde det i øvelse 5 |
| **Udvidet spor** | Byg din egen MCP-server i Python med [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) med 1-2 værktøjer, fx `find_regel` i Ravnsøs driftsregler. Test den med [MCP Inspector](https://github.com/modelcontextprotocol/inspector) |

## *Del 3:* Projektværksted

- Kan dit projekt få gavn af en lille app eller af MCP? Tilføj det som user story.
- Sprint 3 er den sidste. Prioritér hårdt: Hvad skal med til eksamen?
- Læg din app online med GitHub Pages, hvis det giver mening ([GitHub-guide, trin 7](../projekt/github-guide.md)).

!!! warning "Du skal kunne forklare din løsning"
    Koden virker, men forstår du den? Til eksamen skal du kunne forklare, hvad din løsning gør. Bed agenten om at forklare koden, og læs den igennem.

## *Tag* med fra i dag

- Testen skrives, før appen bygges.
- Den, der har bygget, er den dårligste til at teste.
- En prototype er et godt spørgsmål til kunden. Den er ikke et svar.
- MCP er en standard. Hver server er en ny dør, og døren skal have en lås.

## *Guider* til dagen

- [Vibe coding](../guider/vibe-coding.md)
- [Kom i gang med Claude Code via API-nøgle](../guider/claude-code-api-noegle.md)
- [Brug dine Obsidian-noter med AI](../guider/obsidian-og-ai.md)
- [GitHub-guide](../projekt/github-guide.md), trin 6-8

## *Læsning* til gang 6

- Digitaliseringsstyrelsen: [Vejledning om AI-færdigheder](https://digst.dk/media/dlhcbfk0/vejledning-i-ai-faerdigheder.pdf)
- Digitaliseringsstyrelsen: [Hovedvejledning om forbudte former for AI-praksis](https://digst.dk/media/03kdcicv/hovedvejledning-om-de-forbudte-former-for-ai-praksis-efter-ai-forordningens-artikel-5.pdf)
- [Sådan bruger Ravnsø AI i dag](../materialer/ravnsoe-ai-status.md)

## *Prøv* selv

- [ ] **Sprint 3:** Gør produktet færdigt
- [ ] Find ud af, om din arbejdsplads har en AI-politik. Tag den med, hvis du må
- [ ] Gennemgå dit repository: Ligger der tokens, nøgler eller persondata?
- [ ] Tilbagekald de GitHub-tokens, du ikke længere bruger
