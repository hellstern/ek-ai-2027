# *Gang 4:* Agenter og SKILL-filer

[Åbn slides](../slides/gang-4.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-4-arbejdsark.pdf){ .md-button }

!!! tip "Udfyldbare PDF'er"
    Arbejdsarket kan udfyldes direkte i Adobe Acrobat Reader, macOS Preview eller browseren. Husk at gemme filen, når du er færdig.


## *Mål* for dagen

- Du kan forklare forskellen på en chatbot og en agent
- Du kender byggestenene i en agent: model, værktøjer, loop og human-in-the-loop
- Du kan skrive, teste og forbedre en SKILL.md
- Du har holdt sprintreview og retrospektiv for sprint 1

## *Program*

| Tid | Indhold |
|---|---|
| 09:00 | Sprintreview: demo af sprint 1 for en anden gruppe |
| 09:30 | Retrospektiv og planlægning af sprint 2 |
| 09:45 | Oplæg: Fra chatbot til agent |
| 10:30 | Pause |
| 10:45 | Oplæg og demo: SKILL-filer og den åbne standard Agent Skills |
| 11:15 | Hands-on: Skriv din første SKILL.md |
| 12:00 | Frokost |
| 12:30 | Hands-on: Test skillen og forbedr den i runder |
| 13:15 | Hands-on: Samme skill i to værktøjer |
| 13:45 | Pause |
| 14:00 | Projektværksted: Sprint 2 |
| 14:40 | Opsamling, læsning og hjemmeopgave |

## *Agenter*

En agent er en LLM, der i et loop kan bruge værktøjer, træffe små beslutninger og arbejde mod et mål. Byggestenene:

| Byggesten | Spørgsmål |
|---|---|
| Model | Hvilken LLM, og er den god nok til opgaven? |
| Værktøjer | Hvad må agenten gøre: søge, læse filer, køre kode, sende mails? |
| Loop | Hvornår er agenten færdig, og hvad sker der ved fejl? |
| Human-in-the-loop | Hvor skal et menneske godkende, før agenten går videre? |

## *Hands-on:* SKILL-filer

En skill er en mappe med en `SKILL.md`-fil, som indeholder et navn, en beskrivelse og instruktioner til én type opgave. Mappen kan også indeholde scripts, skabeloner og referencedokumenter.

```markdown
---
name: moedereferat
description: Brug når en mødetransskription skal blive til referat med beslutninger og opgaver.
---

# Mødereferat

1. Læs transskriptionen.
2. Skriv et referat på højst 10 linjer.
3. List beslutninger.
4. List opgaver i en tabel med ansvarlig og frist.
5. Skriv [mangler], hvis ansvarlig eller frist ikke fremgår.
```

| Spor | Opgave |
|---|---|
| **Grundspor** | Skriv en SKILL.md til en gentagen opgave fra dit arbejde og test den i Claude |
| **Udvidet spor** | Tilføj et script eller en skabelon til skillen og test den i OpenCode |

Læg skillen i `skills/` i dit repository og commit hver forbedring.

!!! tip "Gode råd"
    - Beskrivelsen afgør, hvornår skillen bruges. Skriv den præcist.
    - Lad scripts regne. LLM'er regner forkert.
    - Test med 3 forskellige input, før du kalder skillen færdig.

## *Projekt* og agilt

- Sprintreview: vis hvad der virker, ikke slides
- Retrospektiv: Hvad gik godt? Hvad gik skidt? Hvad gør vi anderledes?
- Kan dit projekt bruge en skill eller en agent? Tilføj det som user story

## *Læsning* til gang 5

- [Model Context Protocol](https://modelcontextprotocol.io/): introduktionen
- OWASP: [Top 10 for LLM Applications](https://genai.owasp.org/)

## *Prøv* selv

- [ ] **Sprint 2:** Arbejd på de user stories, du har planlagt
- [ ] Installér GitHub Desktop og klon dit repository ([GitHub-guide, trin 6](../projekt/github-guide.md))
- [ ] Kortlæg hvilke data og systemer din løsning skal have adgang til
