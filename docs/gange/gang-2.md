# *Gang 2:* Machine learning, sådan lærer en maskine

**Mandag 1. februar 2027 · kl. 17:00-21:00 · Fremmøde**

[Åbn slides](../slides/gang-2.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-2-arbejdsark.pdf){ .md-button } [Hent AI-mulighedskort (PDF)](../pdf/ai-mulighedskort.pdf){ .md-button }

I aften ser du, hvordan en maskine lærer af data, og du sætter to slags AI op mod hinanden på samme opgave: en trænet model og en sprogmodel. Du starter med at dele dine idéer fra tidsrøver-loggen og regne på, hvad en af dem er værd.

## *Mål* for aftenen

- Du kan regne værdien af en gentagen opgave, brutto og realistisk
- Du kan forklare, hvordan en ML-model bliver til: data, træning, test og evaluering
- Du kan skelne mellem regression, klassifikation, clustering og anomali, og vide, hvornår en fast regel er nok
- Du har trænet din egen model og set, hvordan den kan snydes
- Du kan sammenligne en trænet model og en sprogmodel på samme opgave

## *Program*

| Tid | Aktivitet | Form |
|---|---|---|
| 17:00 | **Check-in.** Del dine tre bedste idéer fra tidsrøver-loggen i grupper af tre, og få feedback | Grupper |
| 17:25 | **Hvor ligger værdien?** Små, gentagne opgaver, fire slags værdi, og sådan regner man | Oplæg |
| 17:40 | **Øvelse 1: Regn på din tidsrøver.** Brutto, realistisk og én værdi, der ikke er tid | Par |
| 18:00 | **Sådan lærer en maskine.** Data, træning, test, overfitting og de fire typer opgaver | Oplæg |
| 18:20 | **Demo: Se en maskine lære.** Byens Cykler forudsiger udlejning i Python | Demo |
| 18:45 | Pause med mad | |
| 19:15 | **Øvelse 2: Hvilken slags løsning?** Otte opgaver placeres | Grupper |
| 19:35 | **Øvelse 3: Træn din egen model** i Teachable Machine | Par |
| 20:00 | **Demo og øvelse 4: Samme opgave, to slags AI.** Fast regel, trænet model og sprogmodel på 20 meldinger | Demo og par |
| 20:45 | Opsamling og hjemmeopgave | Plenum |

## *Check-in:* Del dine idéer

Hver person har 5 minutter: læs dine tre bedste idéer fra tidsrøver-loggen op. De andre spørger: Hvem har problemet? Hvad koster det i dag? Hvilke data findes?

## *Del 1:* Hvor ligger værdien?

De fleste AI-projekter, der lykkes, starter med små, gentagne opgaver. Værdien kan regnes ud:

> **minutter pr. gang × gange om ugen × antal personer × arbejdsuger × timepris**

Eksempel: 6 minutter × 30 gange om dagen × 2 personer × 220 dage = 1.320 timer. Ved 400 kr. i timen er det 528.000 kr. brutto. Men AI tager sjældent hele opgaven. Regn derfor også realistisk, fx med 40 % af tiden: 211.200 kr.

**Fire slags værdi:** sparet tid, færre fejl, hurtigere svar til kunden og bedre beslutninger.

### *Øvelse 1:* Regn på din tidsrøver (20 min)

Vælg en tidsrøver fra din log. Brug 400 kr. i timen, hvis du ikke kender timeprisen.

| | Dit tal |
|---|---|
| Minutter pr. gang | |
| Gange om ugen | |
| Antal personer | |
| Arbejdsuger om året | |
| **Timer om året, brutto** | |
| **Kroner om året, brutto** | |
| Realistisk andel, AI kan tage (%) | |
| **Kroner om året, realistisk** | |
| Én værdi, der ikke er tid | |

## *Del 2:* Sådan lærer en maskine

1. **Data:** Historiske eksempler med det rigtige svar, fx 240 fejlmeldinger, som driften har sat kategori på.
2. **Træning:** Modellen finder mønstre i data, fx hvilke ord der hører til hvilken kategori.
3. **Test:** Modellen prøves på data, den aldrig har set. Det er det eneste tal, der tæller.
4. **Evaluering:** Sammenlign altid med den simple løsning, fx en fast regel. Slår modellen ikke den, er den ikke pengene værd.

**Overfitting:** En model, der er perfekt på træningsdata, kan være dårlig på nye data. Den har lært eksemplerne udenad i stedet for mønstrene.

| Type opgave | Spørgsmål | Eksempel |
|---|---|---|
| **Regression** | Hvor meget? Hvor mange? | Salg næste uge, antal udlejede cykler |
| **Klassifikation** | Hvilken kategori? | Spam eller ikke spam, fejlmeldingens kategori |
| **Clustering** | Hvilke grupper findes der? | Kundegrupper efter købsmønster |
| **Anomali** | Hvad er usædvanligt? | Mistænkelig betaling på et firmakort |

### *Demo:* Se en maskine lære (25 min)

Byens Cykler ApS (fiktiv) vil forudsige, hvor mange cykler de udlejer i morgen. Jeg lader Claude skrive programmet og kører det i JupyterLab. Du skal ikke kunne programmere. Pointen er, at du kan stille de rigtige spørgsmål til det, AI har bygget.

- Data: [byens-cykler-udlejning.csv](../materialer/byens-cykler-udlejning.csv), to års udlejning med ugedag, temperatur, regn og helligdag
- Programmet: [forudsig-cykler.py](../materialer/forudsig-cykler.py), fem trin med danske kommentarer

**Gæt først:** Model A er perfekt på de data, den har set. Model B er lidt dårligere. Hvilken vil du vælge, før du ser resultatet på nye data?

**Seks spørgsmål til en model, som AI har bygget:**

1. Hvilke data er den trænet på, og hvor kommer de fra?
2. Er den testet på data, den ikke har set?
3. Hvad er den simple løsning, og slår modellen den?
4. Hvor tager den fejl, og hvad koster fejlene?
5. Hvad sker der, når virkeligheden ændrer sig?
6. Hvem retter den, når den tager fejl?

Vil du selv prøve: åbn [jupyter.org/try](https://jupyter.org/try), upload de to filer, kopiér koden ind i en notebook, og tryk Kør.

### *Øvelse 2:* Hvilken slags løsning? (20 min)

Placér de otte opgaver i grupper af 3-4. Vælg mellem regression, klassifikation, clustering, anomali, generativ AI, fast regel, workflow og ingen AI.

| # | Opgave | Løsning |
|---|---|---|
| A | Forudsig, hvor mange kilo is en kiosk sælger næste uge | |
| B | Afgør, om en mail er spam | |
| C | Del 5.000 kunder i grupper efter købsmønster, uden at grupperne er kendt på forhånd | |
| D | Opdag en usædvanlig betaling på et firmakort | |
| E | Læg moms til en faktura | |
| F | Skriv et referat af et møde | |
| G | Flyt ordrer fra webshoppen til økonomisystemet hver nat | |
| H | Hold en svær personalesamtale | |

### *Øvelse 3:* Træn din egen model (25 min)

Åbn [Teachable Machine](https://teachablemachine.withgoogle.com), og vælg **Image Project**.

1. Lav 2-3 klasser, fx "kop", "telefon" og "nøgler".
2. Tag 30-50 billeder af hver med dit webcam. Varier vinkel og afstand.
3. Tryk **Train Model**, og test med nye billeder.
4. Prøv bevidst at snyde modellen: tag billederne et andet sted, med en anden baggrund eller med to ting på én gang.

**Skriv ned:** Hvornår tog modellen fejl, og hvorfor? Hvad lærte den egentlig: genstanden eller baggrunden?

**Udvidet spor:** Indlæs [ravnsoe-medarbejdere.csv](../materialer/ravnsoe-medarbejdere.csv) i [Orange Data Mining](https://orangedatamining.com), og find med en klassifikationsmodel, hvad der kendetegner de aktive brugere af Ravnsøs app.

## *Del 3:* Samme opgave, to slags AI

Ravnsø har 20 nye fejlmeldinger, som skal have én af ti kategorier. Tre løsninger sammenlignes:

| Løsning | Hvad kræver den? |
|---|---|
| **Fast regel** med 22 nøgleord, fx "vindue" giver Vinduer | En person, der skriver reglerne |
| **Trænet model** (scikit-learn) | Hundredvis af meldinger, som et menneske har sat kategori på |
| **Sprogmodel** | En god prompt og en liste over kategorier |

**Demo (15 min):** Jeg kører den trænede model med 20, 60 og 240 eksempler. Gæt rækkefølgen, før tallene vises.

### *Øvelse 4:* Nu er det sprogmodellens tur (30 min)

Arbejd i par. Den ene bruger Claude, ChatGPT eller Le Chat. Den anden bruger samme prompt i et andet værktøj.

1. Åbn [ravnsoe-meldinger-nye.txt](../materialer/ravnsoe-meldinger-nye.txt) med meldingerne C1 til C20.
2. Start en ny samtale. Kopiér prompten ind, og indsæt alle 20 meldinger under den.
3. Gem svaret. I må ikke rette i det.
4. Jeg deler facit. Tæl, hvor mange af de 20 værktøjet ramte.

```text
Du skal sortere fejlmeldinger for Ravnsø Boligservice. Giv hver
melding præcis én af disse kategorier:

VVS og varme · Gas · El · Døre og låse · Vinduer · Hvidevarer ·
Indvendigt (gulve, vægge, fliser, skabe, indvendige døre) ·
Skadedyr · Fællesarealer (opgange, elevator, gård, udendørs lys,
postkasser) · Ikke en fejlmelding

Svar i en tabel med tre kolonner: nummer, kategori og en
begrundelse på højst otte ord.

Her er meldingerne:
```

**Diskutér i parret:**

1. Hvilke meldinger tog sprogmodellen fejl af? Er det de samme som den trænede model?
2. Den trænede model krævede 240 mærkede meldinger. Hvad krævede sprogmodellen?
3. Ravnsø får ca. 900 meldinger om måneden. Hvad taler for den ene løsning, og hvad taler for den anden?
4. Kunne de to slags AI arbejde sammen? Hvordan?

## *Tag* med fra i aften

- Værdien sidder i de små, gentagne opgaver. Regn brutto og realistisk.
- En model er kun så god som dens test på nye data. Mål altid mod den simple løsning.
- En trænet model kræver mærkede data. En sprogmodel kræver en god prompt. De kan arbejde sammen.
- Ikke alt skal løses med AI. Moms er en regel.

## *Guider* til aftenen

- [Teknisk grundforståelse](../guider/teknisk-grundforstaaelse.md)

## *Læsning* til gang 3

Ca. 1 time.

| Tekst | Hvorfor | Tid |
|---|---|---|
| [Det agile manifest](https://agilemanifesto.org) og [Scrum Guide 2020](https://scrumguides.org/scrum-guide.html) | Grundlaget for kursets agile ramme. Scrum Guide er 13 sider | 30 min |
| Digitaliseringsstyrelsen: [Guide til virksomheder om generativ kunstig intelligens](https://digst.dk/media/30850/110324-guide-til-virksomheder-om-generativ-kunstig-intelligens.pdf) | Ansvarlig brug set fra en dansk myndighed | 20 min |
| [Værktøjsoversigten](../vaerktoejer.md), afsnittet om kriterier for valg af værktøj | Bruges i gang 3 og i din disposition | 10 min |

## *Prøv* selv

- [ ] Vælg dine 3 kandidater, og forbered en pitch på 2 minutter af den bedste ([AI-mulighedskortet](../projekt/ai-mulighedskort.md))
- [ ] Opret GitHub-konto med to-faktor-godkendelse, hvis du ikke har gjort det
- [ ] Windows: tjek om Power Automate er installeret (søg efter "Power Automate" i startmenuen). Mac og Linux: opret en gratis prøvekonto på [n8n](https://n8n.io), eller installér [Node-RED](https://nodered.org)
