---
marp: true
theme: ek
paginate: true
size: 16:9
footer: EK · Anvendelse af kunstig intelligens · Gang 10
---

<!-- _class: forside -->
<!-- _paginate: false -->

# *Gang 10:* Multimodal AI, drift og formidling

## Fra prototype til noget, der bliver brugt

---

<style scoped>
table { font-size: 0.7em; }
</style>

## *Aftenens* program

| Tid | Indhold |
|---|---|
| 17:00 | Check-in |
| 17:10 | Multimodal AI |
| 17:30 | Øvelse 1: Fra faktura til tabel |
| 18:05 | Øvelse 2: Tal en fejlmelding ind |
| 18:20 | Pause med mad |
| 18:50 | Fra prototype til drift |
| 19:10 | Øvelse 3: Driftskort for dit projekt |
| 19:35 | Øvelse 4: Tre minutter med din chef |
| 19:55 | Øvelse 5: Feedback på disposition |
| 20:25 | Projektværksted |
| 20:45 | Opsamling |

---

## *Multimodal AI:* øjne og ører

| Form | Eksempler |
|---|---|
| Billeder | Foto af en skade, en tavle, et typeskilt |
| Dokumenter | Fakturaer, følgesedler, formularer |
| Tale | Telefonbeskeder, møder, diktat |

---

## *Her* går det galt

- Tal læses forkert på dårlige scanninger
- Fejl rettes i stilhed
- Felter, der mangler, bliver opfundet
- Persondata i billeder og lyd

**AI'en læser. Kode eller et menneske tjekker tallene.**

---

## *Øvelse 1:* Fra faktura til tabel

1. Prompt: leverandør, nummer, dato, sag, beløb, moms, total, bemærkninger
2. Skriv `MANGLER`, hvis feltet ikke står der
3. Fem fakturaer, to værktøjer
4. Sammenlign med facit. Fandt AI'en fejlene?

---

## *Fra prototype* til drift

- Hvad koster det om måneden?
- Hvilken model, og kunne en mindre gøre det?
- Hvem ejer den?
- Hvad bliver logget?
- Hvad sker der ved modelskift?
- Bliver den brugt?

---

<style scoped>
table { font-size: 0.72em; }
</style>

## *Regn* på tokens: 900 meldinger om måneden

| | Pris pr. måned |
|---|---|
| Lille model, 600 tokens ind og 150 ud | ca. 2 kr. |
| Model, der er 20 gange dyrere | ca. 45 kr. |
| Den dyre model i en agent med 30 kald pr. melding | ca. 1.300 kr. |

Eksempelpriser. Tjek altid udbyderens prisliste

---

<!-- _class: tal -->

## 38 → 20

Aktive brugere af Ravnsøs app fra februar til september, ud af 54

---

## *Beslutningstageren* spørger

| Spørgsmål | Du svarer med |
|---|---|
| Hvad løser det? | Problemet i deres ord |
| Hvad er det værd? | Tallet fra gang 2 |
| Virker det? | Tallene fra din testplan |
| Hvad koster det? | Driftskortet |
| Hvad nu? | Én konkret anbefaling |

---

## *Dispositionen* kobler produkt og teori

- Højst 1 normalside i stikord
- Valg af teknik og værktøjer, begrundet
- Agil proces, test og evaluering
- Risici, AI-forordningen og sikkerhed
- Drift og næste skridt
- Litteraturliste vedhæftes

---

<!-- _class: forside -->

# *Til* næste gang

- Sprint 3: Gør produktet færdigt
- Læg driftskortet i `docs/drift.md`
- Ret dispositionen ud fra feedbacken
- Øv dit oplæg på 7-8 minutter med demo mindst to gange
