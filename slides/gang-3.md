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
| 09:45 | Hands-on: modeller i Ollama |
| 10:45 | RAG: embeddings, chunking og vektordatabase |
| 11:15 | Hands-on: lokal RAG på egne dokumenter |
| 13:15 | MVP og planlægning af sprint 1 |

---

## *Lokale modeller* holder data hjemme

- Åbne vægte kan køres på egen maskine
- Data forlader ikke virksomheden
- Mindre modeller, lavere kvalitet
- Godt til fortrolige dokumenter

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
- Svaret kræver flere dokumenter
- Finder modellen på noget?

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
- Find en opgave til din første skill
- Læs om Agent Skills og agenter
