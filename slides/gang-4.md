---
marp: true
theme: ek
paginate: true
size: 16:9
footer: EK · Anvendelse af kunstig intelligens · Gang 4
---

<!-- _class: forside -->
<!-- _paginate: false -->

# *Gang 4:* Agenter og SKILL-filer

## Fra prompt til skill, fra chat til agent

---

## *Dagens* program

| Tid | Indhold |
|---|---|
| 09:00 | Sprintreview og retrospektiv |
| 09:45 | Byg skills, ikke agenter |
| 10:05 | Sikkerhedstjek, byg og A/B-test en skill |
| 11:30 | Frokost |
| 12:15 | Er agenter døde? Fra chat til agent |
| 12:40 | OpenCode og et agentteam |
| 13:50 | Rettigheder, faktatjekker og fire ønsker |

---

## *Sprintreview:* vis det, der virker

- Demo for en anden gruppe
- Hvad blev færdigt, hvad blev ikke?
- Retrospektiv: hvad gør vi anderledes?
- Planlæg sprint 2

---

## *Intelligens* uden ekspertise

- Modellen kan ræsonnere om næsten alt
- Den kender ikke jeres regler og skabeloner
- Erfaren revisor eller matematisk geni til selvangivelsen?
- Svaret: giv agenten ekspertisen, byg ikke en ny agent

Kilde: Zhang og Murag, Anthropic, AI Engineer Code Summit 2025

---

## *En skill* er en mappe med en SKILL.md

- Navn og beskrivelse øverst
- Instruktioner til én type opgave
- Scripts, skabeloner og referencer kan følge med
- Åben standard: Claude, OpenCode og mange flere

---

## *En skill* læses i tre lag

1. **Navn og beskrivelse:** læses altid
2. **Instruktionerne:** når opgaven passer
3. **Filerne:** når instruktionerne henviser til dem

Beskrivelsen afgør, om skillen bliver brugt

---

## *Lagmodellen:* skills er programmerne

| Lag | Svarer til |
|---|---|
| Model | Processoren |
| Agent-runtime | Styresystemet |
| MCP | Forbindelserne til omverdenen |
| Skills | Programmerne med ekspertise |

---

## *Tjek* en fremmed skill før installation

- Hvilke scripts og kommandoer kører den?
- Sender den data ud?
- Ændrer den filer uden for sin mappe?
- Står der skjulte instrukser?
- Grøn, gul eller rød

---

## *A/B-test:* er skillen bedre end en prompt?

| | A: Uden skill | B: Med skill |
|---|---|---|
| Følger reglerne? | | |
| Ens ved to kørsler? | | |
| Antal rettelser | | |

Test også, at skillen **ikke** bruges, når den ikke skal

---

## *Er agenter døde?* Læs overskriften kritisk

- Talen: byg skills, ikke nye agenter til hver opgave
- Overskrifterne: "Anthropic Just Killed AI Agents"
- Talerne arbejder for et firma, der sælger en agent-runtime
- Agenter giver stadig mening ved opdeling, parallelt arbejde og forskellige rettigheder

---

## *Vælg* det enkleste niveau

| Niveau | Hvem bestemmer trinene? |
|---|---|
| LLM-kald | Ét trin, et menneske gør resten |
| Workflow | Mennesker bestemmer faste trin |
| Agent | Modellen vælger selv |

---

## *Autonomitrappen*

1. Foreslår
2. Udarbejder et udkast
3. Handler efter godkendelse
4. Handler og giver besked
5. Handler selv

---

## *Rettigheder* er en del af designet

- En agent er tekst: hvad den skal, og hvad den må
- Hvert værktøj er en ny mulighed og en ny risiko
- Henter websider og skriver filer: pas på
- Et svar med kilder er ikke tjekket, før nogen åbner kilderne

---

<!-- _class: forside -->

# *Til* næste gang

- Sprint 2: arbejd på dine user stories
- Installér GitHub Desktop, og opret konto på Lovable
- Kortlæg data og systemer i din løsning
- Læs guiden om vibe coding og om MCP
