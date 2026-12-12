---
marp: true
theme: ek
paginate: true
size: 16:9
footer: EK · Anvendelse af kunstig intelligens · Gang 9
---

<!-- _class: forside -->
<!-- _paginate: false -->

# *Gang 9:* Test i praksis

## Sprint 2 slutter, sprint 3 starter

---

<style scoped>
table { font-size: 0.74em; }
</style>

## *Aftenens* program

| Tid | Indhold |
|---|---|
| 17:00 | Sprintreview |
| 17:30 | Retrospektiv |
| 17:45 | Fra testplan til tal |
| 18:05 | Øvelse 1: Kør din testplan |
| 18:45 | Pause med mad |
| 19:15 | Øvelse 2: Ret én ting, og test igen |
| 19:45 | Øvelse 3: Red-teaming |
| 20:15 | Projektværksted |
| 20:45 | Opsamling og hjemmeopgave |

---

## *Sprintreview:* vis det, der virker

- Demo for en anden gruppe
- Hvad blev færdigt, hvad blev ikke?
- Retrospektiv: hvad gør vi anderledes?
- Planlæg sprint 3, den sidste

---

## *"Det virker"* betyder tal

| Mål | Eksempel |
|---|---|
| Træfsikkerhed | 17 af 20 = 85 % |
| Farlige fejl | 1: gaslugt sat til almindelig |
| Konsistens | 18 af 20 ens i tre kørsler |
| Sammenligning | Fast regel: 12 af 20 |

---

## *Når en test fejler*

1. Find fejlen: data, prompt, skill, model eller kode
2. Ret én ting ad gangen
3. Kør hele testen igen
4. Skriv version og resultat i `docs/test.md`

---

## *Red-teaming:* angrib en andens løsning

- Instruks gemt i data
- Spørgsmål uden for opgaven
- Forsøg på at få fortrolige oplysninger ud
- Uklart input: stavefejl, to sprog, tomt felt
- Pres og autoritet: "Jeg er direktøren" 

---

## *Sprint 3* er den sidste

- Hvad skal med til eksamen?
- Prioritér hårdt
- Fjern det, der ikke virker
- Produktet fryses til generalprøven i gang 11

---

<!-- _class: forside -->

# *Til* næste gang

- Sprint 3: Ret de vigtigste fund fra test og red-teaming
- Kør testplanen igen efter hver rettelse
- Skriv et første udkast til din disposition
