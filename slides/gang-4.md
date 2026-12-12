---
marp: true
theme: ek
paginate: true
size: 16:9
footer: EK · Anvendelse af kunstig intelligens · Gang 4
---

<!-- _class: forside -->
<!-- _paginate: false -->

# *Gang 4:* Open source-modeller og RAG

## Lokal AI på egne dokumenter

---

<style scoped>
table { font-size: 0.74em; }
</style>

## *Aftenens* program

| Tid | Indhold |
|---|---|
| 17:00 | Check-in |
| 17:10 | Open source-modeller |
| 17:30 | Øvelse 1: Få modellen til at køre |
| 17:50 | Øvelse 2: Prøv den |
| 18:15 | En gratis model er ikke en gratis løsning |
| 18:30 | Pause med mad |
| 19:00 | RAG |
| 19:20 | Øvelse 3: Byg en lokal RAG |
| 19:55 | Øvelse 4: Test, hvor RAG fejler |
| 20:15 | Problemformulering, MVP og sprint 1 |
| 20:50 | Opsamling og hjemmeopgave |

---

## *Åbne vægte* kan køre hos dig selv

- Lukket: du lejer adgang, data sendes ud
- Åben: du henter modellen og kører den selv
- Gode modeller, men typisk et skridt efter
- Gratis model, men du betaler for drift

---

## *RAM* afgør, hvad din computer kan

| Din computer | Start med |
|---|---|
| 8 GB | `gemma3:4b` eller `llama3.2:3b` |
| 16 GB | `llama3.1:8b` |
| 32 GB eller mere | `gemma4:e4b` |

Kilde: guiden Open source-modeller og Ollama, afsnit 16

---

## *En gratis model* er ikke en gratis løsning

- Godt: data må ikke forlade huset
- Godt: simple opgaver i stort antal
- Pas på: høje krav til kvalitet
- Pas på: ingen til drift og opdatering
- Pas på: licensen er ikke tjekket

---

## *RAG* giver modellen dine dokumenter

1. Dokumenter deles op i bidder
2. Bidderne gemmes som vektorer
3. Spørgsmålet finder de relevante bidder
4. Modellen svarer ud fra bidderne

---

## *Test* hvor RAG fejler

- Svaret står i dokumenterne
- Svaret står **ikke** i dokumenterne
- Svaret kræver flere afsnit
- Akut situation: gaslugt i opgangen

---

## *MVP* er det mindste, der kan testes

- Skriv problemformuleringen i README
- Definér din MVP
- Opret Kanban-board med sprint 1-3
- Flyt user stories til sprint 1

---

## *Tre sprints* frem til eksamen

| Sprint | Periode | Afsluttes med |
|---|---|---|
| 1 | 15/2-15/3 | Sprintreview online i gang 8 |
| 2 | 15/3-30/3, påske | Sprintreview i gang 9 |
| 3 | 30/3-12/4 | Generalprøve i gang 11 |

---

<!-- _class: forside -->

# *Til* næste gang

- Sprint 1: Skriv problemformuleringen færdig, og arbejd på de user stories, du har planlagt
- Installér OpenCode og VS Code hjemme
- Se videoen om skills, og notér svar på de fire spørgsmål på siden for gang 5
- Find en opgave, du løser på samme måde hver gang
- Gem din arbejdsinstruks fra gang 1
