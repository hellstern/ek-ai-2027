# *Gang 3:* RPA, værktøjsvalg og dit projekt

**Mandag 8. februar 2027 · kl. 17:00-21:00 · Fremmøde**

[Åbn slides](../slides/gang-3.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-3-arbejdsark.pdf){ .md-button } [Hent AI-mulighedskort (PDF)](../pdf/ai-mulighedskort.pdf){ .md-button }

I aften automatiserer du en kontoropgave med RPA og ser, hvor AI gør automatiseringen klogere. Du lærer at vælge værktøjer ud fra kriterier, og efter pausen vælger du dit eget projekt, får det godkendt og opretter de første user stories på GitHub.

## *Mål* for aftenen

- Du kan forklare, hvad RPA kan, og hvordan RPA og AI spiller sammen
- Du har automatiseret en lille kontoropgave
- Du kan vurdere og begrunde valget af et AI-værktøj ud fra kriterier
- Du kan forklare, hvad en agil tilgang er, og hvorfor AI-projekter bygges i små skridt
- Dit projekt er valgt og godkendt, og dit repository har de første user stories

## *Program*

| Tid | Aktivitet | Form |
|---|---|---|
| 17:00 | **Check-in.** Spørgsmål fra læsningen og status på dine kandidater | Plenum |
| 17:15 | **RPA og intelligent automation.** Hvad RPA kan, grænserne, og hvor AI kommer ind | Oplæg og demo |
| 17:40 | **Øvelse 1: Automatisér en kontoropgave** | Par |
| 18:20 | **Værktøjslandskabet.** Kriterier for valg af værktøj | Oplæg |
| 18:30 | **Øvelse 2: Vurdér to værktøjer** | Par |
| 18:45 | Pause med mad | |
| 19:15 | **Problemklinik og pitch.** Vurdér dine kandidater, pitch dit valg og få det godkendt | Grupper |
| 20:00 | **Agil tilgang og GitHub.** Hvad agilt er, og hvorfor vi samler alt på GitHub | Oplæg |
| 20:20 | **Repository og user stories** på GitHub | Individuelt |
| 20:50 | Opsamling og hjemmeopgave | Plenum |

## *Del 1:* RPA og intelligent automation

**RPA (Robotic Process Automation)** er software, der klikker, kopierer og taster, som et menneske ville gøre det. RPA er regelbaseret: den gør det samme hver gang.

| RPA er god til | RPA er dårlig til |
|---|---|
| Faste trin i faste systemer | Opgaver, hvor man skal forstå tekst |
| Store mængder ens opgaver | Systemer, der ofte ændrer skærmbilleder |
| Systemer uden API | Undtagelser og skøn |

**Intelligent automation** kobler RPA og AI: RPA flytter data, og AI læser, forstår og vurderer undervejs. Fx henter RPA fakturaer fra en mappe, en sprogmodel læser beløb og leverandør, og RPA skriver resultatet i økonomisystemet.

**Demo:** AI-styret browserautomatisering med [Skyvern](https://github.com/Skyvern-AI/skyvern), hvor en sprogmodel finder knapper og felter i stedet for faste regler. Hvad er fordelen, og hvad er risikoen?

### *Øvelse 1:* Automatisér en kontoropgave (40 min)

**Opgaven:** Hver morgen skal nye filer i mappen `Indbakke` registreres i et regneark med filnavn, dato og størrelse, og filerne flyttes til mappen `Behandlet`.

| Spor | Værktøj | Sådan |
|---|---|---|
| **Grundspor, Windows** | [Power Automate Desktop](https://learn.microsoft.com/power-automate/desktop-flows/introduction) | Nyt flow: hent filer i mappe, for hver fil skriv række i Excel, flyt fil |
| **Grundspor, alle platforme** | [n8n](https://n8n.io) eller [Node-RED](https://nodered.org) | Læs mappe, lav en tabel, gem som CSV |
| **Udvidet spor** | n8n med et AI-trin | Læg en sprogmodel ind, der læser hver fil og foreslår en kategori |

**Skriv ned:** Hvilke trin ville gå i stykker, hvis en fil havde et mærkeligt navn? Hvor ville AI gøre løsningen bedre, og hvor ville den gøre den mindre sikker?

## *Del 2:* Værktøjslandskabet

Der kommer nye AI-værktøjer hver uge. Du skal ikke kende dem alle, men du skal kunne vælge og begrunde. Læringsmålet kræver, at du kender "kriterier for udvælgelse af værktøjer til specifikke opgaver", og kriterierne skal med i din disposition.

| Kriterium | Spørgsmål |
|---|---|
| Opgave | Løser værktøjet netop den type opgave, problemet kræver? |
| Data og GDPR | Hvilke data sendes til værktøjet, og må de det? |
| Hosting | Kører det lokalt, i EU eller uden for EU? |
| Licens og pris | Er det open source, gratis med begrænsninger eller betalt? |
| Afhængighed | Hvor svært er det at skifte værktøj senere (lock-in)? |
| Modenhed | Bliver værktøjet vedligeholdt, og er der dokumentation? |
| Kompetencer | Kan brugerne og organisationen selv bruge og vedligeholde det? |
| Platform | Virker det på de styresystemer, brugerne har? |

Se hele [værktøjsoversigten](../vaerktoejer.md).

### *Øvelse 2:* Vurdér to værktøjer (15 min)

Ravnsø vil automatisere registreringen af fakturaer fra håndværkere. Sammenlign Power Automate Desktop og n8n på de otte kriterier. Giv hvert kriterium grøn, gul eller rød, og skriv, hvilket værktøj I ville foreslå jeres direktør, og hvad der skal undersøges først.

## *Del 3:* Vælg dit projekt

1. **Vurdér dine 3 kandidater (10 min)** med pointmodellen i [AI-mulighedskortet](../projekt/ai-mulighedskort.md), trin 3.
2. **Pitch (2 min pr. person)** dit valg for din gruppe. Gruppen giver én styrke og én bekymring.
3. **Godkendelse:** Jeg godkender valget eller beder om en justering.
4. **Repository:** Opret dit repository og de første 5 user stories som issues ([GitHub-guide, trin 2-4](../projekt/github-guide.md)).

!!! tip "Ingen idé?"
    Vælg en case fra [casekataloget](../projekt/casekatalog.md), og tilpas den til din egen arbejdsplads.

## *Del 4:* Agil tilgang og GitHub

**Hvad er agilt?** Agil udvikling betyder, at man arbejder i korte runder, viser noget, der virker, lærer af det og retter kursen. Det modsatte er vandfaldsmodellen, hvor hele planen lægges først, og der testes til sidst. Tankegangen blev samlet i [det agile manifest](https://agilemanifesto.org) fra 2001, som værdsætter:

- **Individer og samspil** frem for processer og værktøjer
- **Fungerende software** frem for omfattende dokumentation
- **Samarbejde med kunden** frem for kontraktforhandling
- **At reagere på forandringer** frem for at følge en plan

Manifestet blev skrevet til softwarefirmaer og deres kunder. Når du bygger en løsning på din egen arbejdsplads, er "kunden" dine kolleger og din leder, altså dem, der skal bruge løsningen.

| | Scrum | Kanban |
|---|---|---|
| Rytme | Sprints med fast længde | Løbende flow |
| Planlægning | Sprintplanlægning | Når der er plads |
| Opfølgning | Sprintreview og retrospektiv | Board og begrænsning af igangværende arbejde |
| På kurset | Tre sprints mellem gangene | Kanban-board i GitHub Projects |

**Hvorfor agilt med AI?** AI-output kan ikke forudsiges på forhånd. Du ved først, om en prompt, en model eller en agent virker, når du har testet den. Derfor bygger vi i små skridt:

- **User stories** beskriver, hvad brugeren skal kunne: "Som driftsmedarbejder vil jeg have meldingerne sorteret, så jeg kan sende dem videre hurtigere."
- **Sprints** er korte perioder med et klart mål. På kurset ligger der tre sprints mellem gangene.
- **Sprintreview** viser, hvad der virker. **Retrospektiv** handler om, hvad vi gør anderledes.

**Hvorfor GitHub?** Opgaver, prompts, skills, kode og dokumentation samles ét sted med fuld historik. AI-assistenter kan kobles direkte på, og dit repository bliver en del af dit eksamensprodukt. Se [GitHub-guiden](../projekt/github-guide.md).

## *Tag* med fra i aften

- RPA flytter data. AI forstår data. Sammen bliver det intelligent automation.
- Vælg værktøj ud fra opgaven og data, ikke ud fra det, der er populært.
- Det bedste projekt starter med et problem, ikke et værktøj.
- AI-output kan ikke forudsiges. Derfor bygger vi i små skridt og tester undervejs.

## *Guider* til aftenen

- [GitHub-guide](../projekt/github-guide.md), trin 2-4
- [Værktøjsoversigten](../vaerktoejer.md)

## *Læsning* til gang 4

- Guiden [Open source-modeller og Ollama](../guider/open-source-modeller.md), afsnit 1-6
- Guiden [Lokale AI-modeller uden GPU](../guider/lokale-modeller-uden-gpu.md)
- En kort introduktion til RAG: [Hvad er retrieval augmented generation?](https://aws.amazon.com/what-is/retrieval-augmented-generation/)

## *Prøv* selv

- [ ] Tjek hvor meget RAM din computer har (Windows: **Indstillinger > System > Om**. Mac: **Om denne Mac**)
- [ ] **Installér [Ollama](https://ollama.com) eller [LM Studio](https://lmstudio.ai), og hent en lille model.** Gør det hjemme, så vi kan bruge tiden i gang 4 på at bruge modellen
- [ ] Skriv acceptkriterier til dine user stories
- [ ] Find 3-5 dokumenter fra dit eget projekt, som en RAG-løsning kunne bruge (uden fortrolige oplysninger)
