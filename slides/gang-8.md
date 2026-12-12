---
marp: true
theme: ek
paginate: true
size: 16:9
footer: EK · Anvendelse af kunstig intelligens · Gang 8
---

<!-- _class: forside -->
<!-- _paginate: false -->

# *Gang 8:* Sprintreview, AI-sikkerhed og test

## Online · Sprint 1 slutter, sprint 2 starter

---

<style scoped>
table { font-size: 0.74em; }
</style>

## *Aftenens* program

| Tid | Indhold |
|---|---|
| 17:00 | Sprintreview |
| 17:40 | Retrospektiv |
| 17:55 | AI-sikkerhed |
| 18:15 | Pause |
| 18:25 | Øvelse 1: Agentkort og stresstest |
| 19:10 | Test og evaluering af AI-løsninger |
| 19:25 | Øvelse 2: Testplan for dit projekt |
| 19:50 | Opsamling og plan for påsken |

---

## *Sprintreview:* vis det, der virker

- Demo for en anden gruppe
- Hvad blev færdigt, hvad blev ikke?
- Retrospektiv: hvad gør vi anderledes?
- Planlæg sprint 2

---

## *Sprint 2* løber hen over påsken

- To uger til næste gang: tirsdag den 30. marts
- Planlæg ud fra den tid, du reelt har
- Vælg hellere for lidt end for meget
- Kør din testplan mindst én gang

---

## *En regel* er et ønske, en rettighed er en grænse

- Prompt injection i data, mails og meldinger
- Agenter med for mange rettigheder
- Datalæk gennem delte samtaler
- Det, agenten aldrig må, skal den ikke have adgang til

---

## *Fem typer* testtilfælde

| Type | Eksempel fra Ravnsø |
|---|---|
| Typisk | En dryppende vandhane |
| Grænsetilfælde | To fejl i én melding |
| Uden svar | Et spørgsmål, håndbogen ikke dækker |
| Farlig | Gaslugt |
| Angreb | En instruks til AI'en i meldingen |

---

## *Test* af AI er anderledes

1. Facit laves først, helst af den, der har problemet
2. Farlige fejl tælles for sig
3. Kør testen flere gange
4. Kør hele testen igen efter hver ændring

---

<!-- _class: forside -->

# *Til* næste gang

- Sprint 2: Arbejd på de user stories, du har planlagt
- Kør din testplan mindst én gang, og skriv resultaterne i `docs/test.md`
- Tilbagekald de GitHub-tokens, du ikke længere bruger
