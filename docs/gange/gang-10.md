# *Gang 10:* Multimodal AI, fra prototype til drift og formidling

**Mandag 5. april 2027 · kl. 17:00-21:00 · Fremmøde**

[Åbn slides](../slides/gang-10.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-10-arbejdsark.pdf){ .md-button }

Indtil nu har AI-løsningerne på kurset arbejdet med tekst. I aften får AI'en øjne og ører: du trækker data ud af håndværkerfakturaer, også en dårlig scanning, og du taler en fejlmelding ind. Derefter ser vi på, hvad der skal til, før en prototype kan bruges i hverdagen: pris, ejer, logning og om folk overhovedet bruger den. Til sidst forklarer du din egen løsning for en "chef" og får feedback på din disposition.

## *Mål* for aftenen

- Du kan forklare, hvordan AI kan læse billeder, dokumenter og tale, og hvor det typisk går galt
- Du har trukket data ud af fakturaer med AI og tjekket resultatet mod et facit
- Du kan regne på, hvad en AI-løsning koster at drive, og beskrive, hvad der skal til, før den kan tages i brug
- Du kan forklare din løsning, dens værdi og dens begrænsninger til en beslutningstager uden fagudtryk
- Din disposition har fået feedback og er tæt på færdig

## *Program*

| Tid | Aktivitet | Form |
|---|---|---|
| 17:00 | **Check-in.** Status på sprint 3 | Plenum |
| 17:10 | **Multimodal AI.** Billeder, dokumenter og tale | Oplæg og demo |
| 17:30 | **Øvelse 1: Fra faktura til tabel** | Par |
| 18:05 | **Øvelse 2: Tal en fejlmelding ind** | Par |
| 18:20 | Pause med mad | |
| 18:50 | **Fra prototype til drift.** Pris, modelvalg, logning, ejer og brug | Oplæg |
| 19:10 | **Øvelse 3: Driftskort for dit projekt** | Individuelt |
| 19:35 | **Øvelse 4: Tre minutter med din chef**, med driftskortet i hånden | Par |
| 19:55 | **Øvelse 5: Feedback på disposition og litteraturliste** | Par |
| 20:25 | **Projektværksted:** gør produktet færdigt | Individuelt |
| 20:45 | Opsamling og plan for generalprøven | Plenum |

## *Del 1:* Multimodal AI

De store modeller kan i dag læse billeder og PDF'er og forstå tale. Det åbner for en masse opgaver i en almindelig virksomhed, hvor data ikke ligger pænt i et system.

| Form | Hvad AI kan | Eksempler fra arbejdspladsen |
|---|---|---|
| **Billeder** | Beskrive, kategorisere og finde detaljer | Foto af en skade i en fejlmelding, en tavle efter et møde, et skilt på en maskine |
| **Dokumenter** | Læse tekst og tal og gøre dem til struktureret data | Fakturaer, følgesedler, formularer, kontrakter og scannede breve |
| **Tale** | Skrive tale ned, opsummere og svare med stemme | Telefonbeskeder, mødereferater, diktat ude på opgaver |

I gang 3 så du intelligent automation: RPA flytter data, og AI læser undervejs. Multimodal AI er den del, der læser.

**Her går det typisk galt:**

| Problem | Eksempel | Modtræk |
|---|---|---|
| Tal læses forkert | 8 bliver til 3 på en dårlig scanning | Kræv en kontrol, fx at subtotal plus moms giver totalen |
| Fejl rettes i stilhed | Modellen regner momsen rigtigt, selv om fakturaen er forkert | Bed om det, der står, ikke det, der burde stå |
| Felter, der mangler, opfindes | Et sagsnummer, der ikke findes på fakturaen | Bed modellen skrive `MANGLER` i stedet for at gætte |
| Persondata i billeder og lyd | Navne, ansigter, helbredsoplysninger | Trafiklyset fra gang 7. Fjern det, før du uploader |

**Reglen fra gang 9 gælder også her:** AI'en læser, og kode eller et menneske tjekker tallene.

### *Øvelse 1:* Fra faktura til tabel (35 min)

> "Vi taster næsten 600 håndværkerfakturaer i hånden hver måned. Kan AI ikke bare læse dem?"
> **Ali Sørensen, driftsleder**

Hent [ravnsoe-fakturaer.zip](../materialer/ravnsoe-fakturaer.zip) med fem fakturaer. Én af dem er en dårlig scanning.

1. Skriv en prompt, der trækker disse felter ud som en tabel: leverandør, fakturanummer, dato, sagsnummer, beløb uden moms, moms, total og bemærkninger. Bed om `MANGLER`, hvis et felt ikke står på fakturaen.
2. Kør prompten på alle fem fakturaer i to forskellige værktøjer, fx ChatGPT, Claude eller Mistral Le Chat.
3. Sammenlign med facit, som jeg udleverer. Hvor mange felter var rigtige? Fandt værktøjerne de fejl og problemer, der gemmer sig i fakturaerne?
4. Ret prompten én gang, og kør igen.

| Spor | Ekstra |
|---|---|
| **Grundspor** | Prøv også med dine egne billeder eller PDF'er fra arbejdet, hvis du har taget dem med |
| **Udvidet spor** | Kør en lokal visionsmodel i Ollama, fx Qwen2.5-VL eller Gemma 3, så fakturaerne ikke forlader din computer. Eller bed en kodeagent lave et script, der returnerer JSON og selv tjekker, om subtotal plus moms giver totalen |

### *Øvelse 2:* Tal en fejlmelding ind (15 min)

Den ene i parret er beboer og indtaler en fejlmelding på 30-60 sekunder på telefonen, gerne med lidt baggrundsstøj og en tøven undervejs. Den anden lader en AI skrive den ned og sortere den med din arbejdsinstruks fra gang 1 eller din skill fra gang 5.

- Blev det, beboeren sagde, skrevet rigtigt ned? Også adresse og tal?
- Blev kategori og hast de samme, som hvis meldingen var skrevet?

**Udvidet spor:** Brug en lokal tale til tekst-model, fx Whisper, så lyden ikke forlader din computer.

## *Del 2:* Fra prototype til drift

Mange AI-projekter stopper efter piloten. Ikke fordi teknikken ikke virker, men fordi ingen har tænkt over, hvad der skal ske bagefter.

| Spørgsmål | Hvorfor det er vigtigt |
|---|---|
| **Hvad koster det om måneden?** | Tokens, licenser og den tid, nogen bruger på at passe løsningen |
| **Hvilken model?** | En lille model er ofte billig og god nok. Test det, før du vælger den store |
| **Hvem ejer den?** | Én person skal have ansvaret for, at løsningen virker, og hvem man kontakter, når den ikke gør |
| **Hvad bliver logget?** | Uden log kan du ikke finde fejl eller vise, hvad løsningen har gjort |
| **Hvad sker der, når modellen opdateres?** | Udbyderen skifter model. Så skal din testplan køres igen. Det er regressionstesten fra gang 8 |
| **Bliver den brugt?** | Oplæring, forankring hos lederen og en plan for at følge brugen |

**Regn på tokens.** Ravnsø får ca. 900 fejlmeldinger om måneden. Hvis en sortering bruger ca. 600 tokens ind og 150 tokens ud, og prisen er 2 kr. pr. million tokens ind og 8 kr. pr. million tokens ud, bliver det:

| | Beregning | Pris pr. måned |
|---|---|---|
| Ind | 900 × 600 = 540.000 tokens | ca. 1,10 kr. |
| Ud | 900 × 150 = 135.000 tokens | ca. 1,10 kr. |
| **I alt med en lille model** | | **ca. 2 kr.** |
| Med en model, der er 20 gange dyrere | | ca. 45 kr. |
| Med den dyre model i en agent, der laver 30 kald pr. melding | | ca. 1.300 kr. |

Priserne er eksempler. Tjek altid udbyderens aktuelle prisliste. Pointen er, at tokens sjældent er den store udgift for en enkel løsning. Det er de mange kald i en agent og tiden til at passe løsningen.

**Bliver den brugt?** Ravnsøs medarbejderapp fra det udvidede spor i gang 2 havde 38 aktive brugere i februar og 20 i september ud af 54 med adgang ([ravnsoe-aktive-pr-maaned.csv](../materialer/ravnsoe-aktive-pr-maaned.csv)). En løsning, der virker, men ikke bliver brugt, skaber ingen værdi.

### *Øvelse 3:* Driftskort for dit projekt (25 min)

Udfyld driftskortet i arbejdsarket for din egen løsning:

| Felt | Dit svar |
|---|---|
| Pris pr. måned | Tokens, licenser og timer |
| Model og hvorfor | Kunne en mindre eller lokal model gøre det? |
| Ejer | Navn eller rolle på din arbejdsplads |
| Log | Hvad gemmes, og hvor længe? |
| Ved modelskift | Hvem kører testplanen igen? |
| Oplæring | Hvem skal lære den, og hvordan? |
| Stop | Hvornår skal løsningen slukkes eller laves om? |

Læg driftskortet i dit repository som `docs/drift.md`. Det er godt stof til eksaminationssamtalen.

## *Del 3:* Formidling til samarbejdspartnere

Læringsmålet kræver, at du kan "formidle anvendelse og muligheder såvel generelt som specifikt indenfor specialiseringen til samarbejdspartnere". En samarbejdspartner er sjældent en, der vil høre om embeddings. Det er din leder, en kollega eller en anden afdeling på din arbejdsplads, der skal beslutte, om løsningen skal bruges.

| Beslutningstageren spørger | Du svarer med |
|---|---|
| Hvad løser det? | Problemet i deres ord, ikke i dine |
| Hvad er det værd? | Tallet fra gang 2: brutto og realistisk |
| Virker det? | Tallene fra din testplan, inkl. de farlige fejl |
| Hvad koster det, og hvem passer det? | Driftskortet |
| Hvad kan gå galt? | Risikoklasse, data og hvem der står inde for resultatet |
| Hvad skal jeg gøre nu? | Én konkret anbefaling og næste skridt |

**Tre regler:** Sig det vigtigste først. Vis det, der virker, i stedet for at forklare det. Vær ærlig om grænserne. En beslutningstager, der opdager en skjult begrænsning, stoler ikke på resten.

### *Øvelse 4:* Tre minutter med din chef (20 min)

Arbejd i par. Fortæl kort din makker, hvem der skal sige ja til din løsning på din arbejdsplads, fx din nærmeste leder eller direktøren. Makkeren spiller den person. Du har 3 minutter til at forklare løsningen og få et ja til næste skridt. Chefen må afbryde og stille ét kritisk spørgsmål, gerne om pris eller drift. Byt roller.

Skriv bagefter i arbejdsarket: Hvilket spørgsmål kunne du ikke svare godt på? Hvilket fagudtryk skulle du have undgået?

## *Del 4:* Dispositionen

Dispositionen er højst én normalside i stikordsform med det teoretiske grundlag for dit produkt. Litteraturlisten vedhæftes. Du har lavet et første udkast og udfyldt tabellen "Kursets emner i dit projekt" hjemme.

!!! tip "Forslag til opbygning"
    1. Problemet og hvem der har det
    2. Valg af AI-teknik og værktøjer, og hvorfor
    3. Agil tilgang: sprints, test og hvad du lærte undervejs
    4. Test og evaluering af løsningen
    5. Risici, AI-forordningen og sikkerhed
    6. Drift, værdi for virksomheden og næste skridt

| Emne | Gang |
|---|---|
| Prompting og test mod facit | 1 |
| Machine learning | 2 |
| RPA og valg af værktøjer | 3 |
| Open source og RAG | 4 |
| Agenter og SKILL-filer | 5 |
| Vibe coding og MCP | 6 |
| AI-forordningen, AI-parathed og AI-politik | 7 |
| AI-sikkerhed, test og evaluering | 8-9 |
| MCP til Power BI og ERP | 9 |
| Multimodal AI og drift | 10 |
| Agil tilgang | 3-11 |

Ikke alle emner skal indgå, men du skal kunne forklare dine valg og fravalg. Brug kriterierne for valg af værktøj i [værktøjsoversigten](../vaerktoejer.md).

### *Øvelse 5:* Feedback på disposition og litteraturliste (30 min)

Byt disposition med en medstuderende. Giv feedback på tre ting: Kan jeg se koblingen mellem teori og produkt? Er der kilder til påstandene? Kan den læses på to minutter?

## *Tag* med fra i aften

- AI kan læse billeder, dokumenter og tale, men tal skal tjekkes af kode eller et menneske.
- Bed om det, der står, og `MANGLER`, hvis det ikke står der.
- Tokens er sjældent den store udgift. Det er agentens mange kald og tiden til at passe løsningen.
- En løsning uden ejer, log og plan for modelskift er en prototype.
- Sig det vigtigste først, og sig det i modtagerens ord.

## *Guider* til aftenen

- [Lokale modeller uden GPU](../guider/lokale-modeller-uden-gpu.md), hvis du vil køre en visionsmodel lokalt
- [Præsentationer med AI](../guider/praesentationer-med-ai.md), afsnittet om eksamensoplægget

## *Læsning* til gang 11

- Læs [Projekt og eksamen](../projekt/eksamen.md), især tjeklisten
- Gennemgå dine retrospektiver fra sprint 1-3

## *Prøv* selv

- [ ] **Sprint 3:** Gør produktet færdigt. Det fryses til generalprøven
- [ ] Læg driftskortet i dit repository som `docs/drift.md`
- [ ] Ret dispositionen ud fra feedbacken
- [ ] Øv dit oplæg på 7-8 minutter med demo mindst to gange
- [ ] Lav en backup af demoen: video eller skærmbilleder
