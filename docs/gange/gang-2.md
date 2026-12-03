# *Gang 2:* AI og automatisering, ML og RPA

[Åbn slides](../slides/gang-2.html){ .md-button .md-button--primary } [Hent AI-mulighedskort (PDF)](../pdf/ai-mulighedskort.pdf){ .md-button }

!!! tip "Udfyldbare PDF'er"
    Arbejdsarket kan udfyldes direkte i Adobe Acrobat Reader, macOS Preview eller browseren. Husk at gemme filen, når du er færdig.


## *Mål* for dagen

- Du kan forklare, hvordan en machine learning-model trænes, testes og evalueres
- Du ved, hvad RPA kan, hvor grænsen går, og hvordan RPA og AI spiller sammen
- Du har valgt og fået godkendt dit projekt
- Du har oprettet repository og de første user stories på GitHub

## *Program*

| Tid | Indhold |
|---|---|
| 09:00 | Check-in |
| 09:15 | Oplæg: Machine learning uden matematik. Data, træning, test, bias |
| 09:45 | Hands-on: Træn en model i Teachable Machine |
| 10:30 | Pause |
| 10:45 | Hands-on: Klassisk ML på et datasæt (Orange eller notebook) |
| 11:30 | Problemklinik: Vurdér dine 3 kandidater |
| 12:00 | Frokost |
| 12:30 | Oplæg og demo: RPA og intelligent automation |
| 13:00 | Hands-on: Automatisér en kontoropgave |
| 13:45 | Pause |
| 14:00 | Pitch af projekter og godkendelse. Repository og user stories |
| 14:40 | Opsamling, læsning og hjemmeopgave |

## *Hands-on:* Machine learning

### *Øvelse 1:* Billedmodel i Teachable Machine

Træn en model, der kan skelne mellem 2-3 genstande, med billeder fra dit webcam eller din mobil. Test modellen på nye billeder.

- Hvad sker der, hvis du tager billederne forskellige steder?
- Hvornår tager modellen fejl, og hvorfor?

### *Øvelse 2:* Klassisk ML på et datasæt

| Spor | Værktøj |
|---|---|
| **Grundspor** | Orange Data Mining: indlæs datasæt, træn en klassifikationsmodel, se træfsikkerhed |
| **Udvidet spor** | Færdigt Python-notebook med scikit-learn: skift model, data og parametre |

## *Hands-on:* RPA

Automatisér en gentagen kontoropgave, fx at flytte data fra en mappe med filer ind i et regneark.

| Spor | Værktøj |
|---|---|
| **Grundspor, Windows** | Power Automate Desktop (gratis i Windows 11) |
| **Grundspor, alle platforme** | n8n eller Node-RED |
| **Udvidet spor** | RPA Framework med Robot Framework, eller n8n med et AI-trin |

**Demo:** Skyvern viser AI-styret browserautomatisering, hvor en vision-sprogmodel finder knapper og felter i stedet for faste regler. Diskussion: regelbaseret eller AI-baseret automatisering?

## *Projekt* og agilt

- Problemklinik med pointmodellen i [AI-mulighedskortet](../projekt/ai-mulighedskort.md), trin 3
- Pitch på 2 minutter og godkendelse fra underviseren
- Opret repository og de første 5 user stories som issues ([GitHub-guide, trin 2-4](../projekt/github-guide.md))

!!! tip "Ingen idé?"
    Vælg en case fra [casekataloget](../projekt/casekatalog.md) og tilpas den til en virksomhed, du kender.

## *Læsning* til gang 3

- Google: [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course), de første moduler
- [Ollama](https://ollama.com/): forsiden og dokumentationen om at hente og køre en model
- En kort introduktion til RAG (retrieval augmented generation), udleveres

## *Prøv* selv

- [ ] Installér Ollama og hent en lille model, fx en Gemma- eller Qwen-model
- [ ] Find 3-5 dokumenter, du vil bruge i RAG-øvelsen (uden fortrolige oplysninger)
- [ ] Skriv acceptkriterier til dine user stories
