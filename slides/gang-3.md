---
marp: true
theme: ek
paginate: true
size: 16:9
footer: EK · Anvendelse af kunstig intelligens · Gang 3
---

<!-- _class: forside -->
<!-- _paginate: false -->

# *Gang 3:* Open source-modeller og RAG

## Lokal AI på egne dokumenter

---

## *Dagens* program

| Tid | Indhold |
|---|---|
| 09:15 | Open source-modeller og datasuverænitet |
| 09:45 | Installér en model i makkerpar, og prøv den |
| 11:05 | En gratis model er ikke en gratis løsning |
| 11:30 | Frokost |
| 12:15 | RAG, og byg en lokal RAG på Ravnsøs håndbog |
| 13:20 | Test, hvor RAG fejler |
| 13:55 | MVP og planlægning af sprint 1 |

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

<!-- _class: forside -->

# *Til* næste gang

- Sprint 1: arbejd på dine user stories
- Installér OpenCode og VS Code
- Gem din arbejdsinstruks fra gang 1
- Læs om Agent Skills og agenter
