# *Gang 5:* Vibe coding og MCP

[Åbn slides](../slides/gang-5.html){ .md-button .md-button--primary }

## *Mål* for dagen

- Du kan bygge en lille app med vibe coding og kender metodens grænser
- Du kan forklare, hvad MCP er, og hvorfor det er blevet en standard
- Du kan koble en AI-assistent til data eller et system via MCP
- Du har holdt sprintreview og retrospektiv for sprint 2

## *Program*

| Tid | Indhold |
|---|---|
| 09:00 | Sprintreview: demo af sprint 2 for en anden gruppe |
| 09:30 | Retrospektiv og planlægning af sprint 3 |
| 09:45 | Oplæg og demo: Vibe coding med OpenCode |
| 10:15 | Hands-on: Vibe-code en lille app |
| 10:45 | Pause |
| 11:00 | Hands-on: Fortsat, med commits og test |
| 12:00 | Frokost |
| 12:30 | Oplæg og demo: MCP |
| 13:00 | Hands-on: Kobl en MCP-server på |
| 13:45 | Pause |
| 14:00 | Projektværksted: Sprint 3 |
| 14:40 | Opsamling, læsning og hjemmeopgave |

## *Hands-on:* Vibe coding

Byg en lille webapp eller et script i OpenCode, fx en registrering af udstyr, en simpel beregner eller en side, der viser data fra en fil.

| Spor | Opgave |
|---|---|
| **Grundspor** | OpenCode med en cloud-model, eller [Lovable](https://lovable.dev) i browseren uden installation. Beskriv appen i en prompt og byg den i små skridt |
| **Udvidet spor** | Brug også en lokal model via Ollama og sammenlign. Skriv test, og bed agenten om at forklare koden |

**Arbejd sådan:**

1. Beskriv appen som 3 user stories
2. Byg én user story ad gangen
3. Test i browseren
4. Commit, hver gang noget virker ([GitHub-guide, trin 6](../projekt/github-guide.md))
5. Læg appen online med GitHub Pages, hvis det giver mening ([trin 7](../projekt/github-guide.md))

!!! warning "Grænser for vibe coding"
    Koden virker, men forstår du den? Til eksamen skal du kunne forklare, hvad din løsning gør. Bed agenten om at forklare koden, og læs den igennem.

## *Hands-on:* MCP

MCP (Model Context Protocol) er en åben standard for, hvordan en AI-assistent får adgang til værktøjer og data.

| Spor | Opgave |
|---|---|
| **Grundspor** | Kobl en færdig MCP-server på, fx filsystem eller GitHub, og lad assistenten arbejde med dine filer eller issues |
| **Udvidet spor** | Byg din egen MCP-server i Python med 1-2 værktøjer og test den med MCP Inspector |

Prøv GitHubs MCP-server: Bed assistenten om at oprette tre issues ud fra en mødetekst ([GitHub-guide, trin 8](../projekt/github-guide.md)).

## *Projekt* og agilt

- Kan din løsning få gavn af en lille app eller af MCP? Tilføj det som user story
- Sprint 3 er den sidste. Prioritér hårdt: Hvad skal med til eksamen?

## *Læsning* til gang 6

- Digitaliseringsstyrelsen: [Vejledning om AI-færdigheder](https://digst.dk/media/dlhcbfk0/vejledning-i-ai-faerdigheder.pdf)
- Digitaliseringsstyrelsen: [Hovedvejledning om forbudte former for AI-praksis](https://digst.dk/media/03kdcicv/hovedvejledning-om-de-forbudte-former-for-ai-praksis-efter-ai-forordningens-artikel-5.pdf)

## *Prøv* selv

- [ ] **Sprint 3:** Gør produktet færdigt
- [ ] Find ud af, om din arbejdsplads har en AI-politik. Tag den med, hvis du må
- [ ] Gennemgå dit repository: Ligger der tokens, nøgler eller persondata?
