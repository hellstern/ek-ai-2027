# *Gang 3:* Open source-modeller og RAG

[Åbn slides](../slides/gang-3.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-3-arbejdsark.pdf){ .md-button }

!!! tip "Udfyldbare PDF'er"
    Arbejdsarket kan udfyldes direkte i Adobe Acrobat Reader, macOS Preview eller browseren. Husk at gemme filen, når du er færdig.


## *Mål* for dagen

- Du kender forskellen på lukkede modeller og open source-modeller med åbne vægte
- Du kan køre en model lokalt og vurdere, hvornår lokal drift giver mening
- Du kan forklare og bygge en simpel RAG-løsning
- Dit projekt har en problemformulering, en MVP og en plan for sprint 1

## *Program*

| Tid | Indhold |
|---|---|
| 09:00 | Check-in og status på projektvalg |
| 09:15 | Oplæg: Open source-modeller, Hugging Face og datasuverænitet |
| 09:45 | Hands-on: Kør og sammenlign modeller i Ollama |
| 10:30 | Pause |
| 10:45 | Oplæg: RAG med embeddings, chunking og vektordatabase |
| 11:15 | Hands-on: Lokal RAG på egne dokumenter, del 1 |
| 12:00 | Frokost |
| 12:30 | Hands-on: RAG del 2, test hvor den rammer forkert |
| 13:15 | Oplæg: MVP, problemformulering og sprintplanlægning |
| 13:45 | Pause |
| 14:00 | Projektværksted: Kanban-board og plan for sprint 1 |
| 14:40 | Opsamling, læsning og hjemmeopgave |

## *Hands-on:* Lokale modeller

Kør 2-3 modeller i Ollama og sammenlign dem på samme opgave.

| Kriterium | Model A | Model B | Cloud-model |
|---|---|---|---|
| Hastighed | | | |
| Kvalitet | | | |
| Dansk sprog | | | |
| Hvor er data? | Lokalt | Lokalt | Udbyderens servere |

## *Hands-on:* RAG på egne dokumenter

| Spor | Værktøj |
|---|---|
| **Grundspor** | Open WebUI med Ollama, eller AnythingLLM. Upload dokumenter som vidensbase og chat med dem |
| **Udvidet spor** | Egen RAG-pipeline i Python med vektordatabase (fx Chroma). Eksperimentér med chunk-størrelse |

Test bevidst svagheder:

- Spørgsmål, hvor svaret står i dokumenterne
- Spørgsmål, hvor svaret **ikke** står i dokumenterne. Finder modellen på noget?
- Spørgsmål, hvor svaret kræver information fra flere dokumenter

## *Projekt* og agilt

- Skriv problemformuleringen i din README
- Definér din MVP: Hvad er det mindste, der kan vises og testes?
- Opret Kanban-board med iterationer for sprint 1-3 ([GitHub-guide, trin 5](../projekt/github-guide.md))
- Planlæg sprint 1: Hvilke user stories flyttes til Sprint-kolonnen?

## *Læsning* til gang 4

- [Agent Skills](https://agentskills.io/): hvad er en skill, og hvordan er SKILL.md bygget op
- Anthropic: [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

## *Prøv* selv

- [ ] **Sprint 1:** Arbejd på de user stories, du har planlagt
- [ ] Installér OpenCode og VS Code
- [ ] Find en opgave, du løser på samme måde hver gang. Den bliver til din første SKILL-fil
