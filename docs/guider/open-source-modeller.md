# Open source-modeller og Ollama

**Guide til kurset Anvendelse af kunstig intelligens · EK · Tue Hellstern**

!!! note "Om guiden"
    Guiden er oprindeligt lavet til et 8-ugers AI-forløb og er tilpasset dette kursus. Eksemplerne bruger fiktive virksomheder, bl.a. Ravnsø Boligservice A/S, som også er kursets gennemgående case.

Denne vejledning er en generel introduktion til open source-modeller. Den forklarer, hvad åbne modeller er, hvornår de giver mening på en arbejdsplads, hvad de koster, hvordan det står til med sikkerhed og kvalitet, hvordan du installerer og kører dem på din egen computer med Ollama eller LM Studio, og hvordan du finder den rigtige model til en opgave.

Vejledningen er skrevet til medarbejdere, der skal vurdere og bruge AI på deres arbejdsplads, ikke til udviklere. Du skal ikke kunne programmere for at bruge den.

*Tjekket 5. november 2026. Opdateret 10. november 2026 med afsnit 15 om leaderboards. Udvalget af modeller ændrer sig hver måned, så tjek altid modelsiden på [ollama.com/library](https://ollama.com/library), før du foreslår en bestemt model på din arbejdsplads. Afsnit 15 viser, hvordan du selv finder de aktuelle kandidater.*

## Indhold

1. Hvad er en open source-model?
2. Hvorfor bruge åbne modeller?
3. Problemerne, du skal kende
4. Sikkerhed: data, Kina og din egen computer
5. Licenser og lovgivning
6. Kvalitet: hvor gode er de?
7. Danske modeller: giver de mening?
8. Økonomi: hvad koster det?
9. Brug i virksomheder: din arbejdsplads
10. Specialiserede modeller
11. Hardware: RAM og VRAM
12. Ollama: sådan kører du modeller lokalt
13. Installation af Ollama
14. LM Studio: alternativet med grafisk brugerflade
15. Leaderboards: sådan finder du den rigtige model
16. Oversigt over modeller
17. Installation og kørsel af de enkelte modeller
18. Kommandoer på én side
19. Fejlfinding
20. Ordliste
21. Kilder

---

## 1. Hvad er en open source-model?

En sprogmodel består af et program og en meget stor fil med tal, de såkaldte **vægte**. Vægtene er det, modellen har lært under træningen. Hos Claude, ChatGPT og Mistral Vibe ligger vægtene hos udbyderen, og du lejer adgang via en hjemmeside eller et API. Det kaldes en **lukket model**.

Ved en **åben model** kan du hente vægtene ned og køre modellen på din egen computer, på en server i virksomheden eller hos en hostingudbyder, du selv vælger.

### Open source eller open weights?

Ordet "open source" bruges løst. De fleste åbne modeller er strengt taget **open weights**: vægtene er frie, men træningsdata og den fulde opskrift er ikke offentlige. Det betyder, at du kan bruge modellen, men ikke helt kan efterprøve, hvad den er trænet på. I denne vejledning bruger vi "åbne modeller" om begge dele.

| | Lukkede modeller | Åbne modeller |
|---|---|---|
| **Eksempler** | Claude, ChatGPT, Gemini, Mistral Vibe | Gemma, Qwen, Llama, gpt-oss, Ministral, DeepSeek, Munin |
| **Adgang** | Du lejer adgang via en tjeneste | Du henter modellen og kører den selv |
| **Data** | Sendes til udbyderen | Bliver hos dig, når modellen kører lokalt |
| **Kvalitet** | Højest | Lavere, især de små modeller og på dansk |
| **Pris** | Abonnement eller betaling pr. brug | Gratis model, men du betaler for hardware og drift |
| **Licens** | Udbyderens vilkår | Forskellige licenser. Nogle tillader alt, andre har begrænsninger |

### Hvem laver dem?

De store åbne modelfamilier kommer i dag fra en håndfuld laboratorier: Google (Gemma), OpenAI (gpt-oss), Meta (Llama), Mistral i Frankrig (Ministral og Mistral Small), og fra Kina Alibaba (Qwen), DeepSeek, Zhipu (GLM) og Moonshot (Kimi). I Danmark udvikler Danish Foundation Models, et samarbejde mellem Aarhus Universitet, Københavns Universitet, Syddansk Universitet og Alexandra Instituttet, åbne modeller til dansk (Munin og Mimir).

## 2. Hvorfor bruge åbne modeller?

**Data bliver hjemme.** Når modellen kører lokalt, sendes der ingen tekst til en udbyder. Det er det første, virksomheder med fortrolige data spørger om: advokater, revisorer, kommuner, sundhed og virksomheder med forretningshemmeligheder.

**Ingen brugsgrænse og ingen pris pr. bruger.** Begrænsningen er computerens hukommelse og hastighed, ikke et abonnement. Det betyder noget for opgaver, der gentages mange tusinde gange.

**Virker uden internet.** En lokal model svarer også i et fly, i en kælder eller på en maskine, der med vilje ikke er på nettet.

**Uafhængighed og digital suverænitet.** Virksomheden er ikke bundet til én amerikansk udbyder, der kan ændre pris, vilkår eller model fra den ene dag til den anden. Det er et argument, mange offentlige organisationer lytter til.

**Kontrol.** Modellen ændrer sig ikke, før du selv opdaterer den. Det gør det lettere at teste og dokumentere en løsning.

**Tilpasning.** Åbne modeller kan efteruddannes (finjusteres) på virksomhedens egne data. Det er et projekt for specialister, men muligheden findes.

## 3. Problemerne, du skal kende

**Lavere kvalitet.** De modeller, der kan køre på en almindelig bærbar, er markant svagere end Claude og ChatGPT. De laver flere fejl, er dårligere til dansk og kan sjældnere klare lange, komplekse opgaver.

**Hardware.** Modellen skal ligge i computerens hukommelse (RAM eller grafikkortets hukommelse). Mange kontorcomputere har kun 8 eller 16 GB, og så er det kun de mindste modeller, der kan køre.

**Hastighed.** På en computer uden grafikkort kan en lokal model være flere minutter om et langt svar.

**Drift og ansvar.** En gratis model er ikke en gratis løsning. Nogen skal installere, opdatere, sikre og overvåge den. Hos Claude gør Anthropic det. Hos en lokal model gør virksomheden det selv.

**Ingen værktøjer med i købet.** Lukkede tjenester har projekter, filer, skills, websøgning og integrationer. En lokal model er "bare" modellen. Resten skal bygges eller sættes op.

**Licenser.** Ikke alle åbne modeller må bruges til alt. Se afsnit 5.

**Hurtig udvikling.** Den model, der er bedst i dag, er sjældent den bedste om et halvt år. Det kræver, at nogen holder øje.

## 4. Sikkerhed: data, Kina og din egen computer

### Lokal kørsel holder data hjemme

Når en model kører i Ollama på din egen computer, sendes dine prompts og svar ikke til Ollama eller til den, der har lavet modellen. Det er den vigtigste sikkerhedsfordel ved åbne modeller.

**Pas på skymodeller.** Ollama har også en sky. Modeller med `-cloud` i navnet, fx `gpt-oss:20b-cloud`, kører på Ollamas servere, primært i USA, med mulighed for at blive sendt til Europa og Singapore ved travlhed. Ollama oplyser, at de ikke gemmer data fra skymodellerne. Det er en politik, du skal stole på, ikke noget, du selv kan efterprøve. Brug aldrig skymodeller til fortrolige data.

### Kina: hvad er risikoen egentlig?

Flere af de bedste åbne modeller kommer fra Kina, fx Qwen fra Alibaba og DeepSeek. Spørgsmålet "er det sikkert?" har to forskellige svar, og det er vigtigt at holde dem adskilt.

**1. De kinesiske apps og API'er.** Bruger du DeepSeeks egen app eller hjemmeside, sendes dine data til Kina. Kinesisk lovgivning giver myndighederne adgang til oplysninger fra kinesiske selskaber. Derfor lukkede Statens IT i februar 2025 for adgangen til DeepSeek på statens arbejdscomputere, og Folketinget forbød brugen på udleverede enheder. Flere andre lande har gjort det samme for offentligt ansatte.

**2. Modellen kørt lokalt.** Henter du vægtene og kører modellen i Ollama, sendes der ingen data til Kina. Digitaliseringsministeren har selv peget på, at en open source-model som DeepSeek kan køres lokalt uden internetforbindelse, og at man så kan bruge den uden risiko for, at data bliver delt. Datarisikoen forsvinder altså, men der er stadig andre forhold at vurdere:

- **Holdninger og censur.** En model afspejler dem, der har trænet den. Den amerikanske myndighed CAISI (under NIST) vurderede i september 2025 tre DeepSeek-modeller og fandt, at de gentog vildledende fortællinger fra det kinesiske kommunistparti fire gange så ofte som de amerikanske modeller, de blev sammenlignet med, og at de var lettere at narre til skadelige svar. Uafhængige test viser til gengæld, at en del kinesiske modeller svarer frit på følsomme emner, når de køres uden for Kina. Billedet er blandet, og det er ikke det samme for alle modeller.
- **Skjult adfærd.** Der er ikke fundet bevis for, at kinesiske modeller indeholder skjult, skadelig adfærd. Men det kan heller ikke udelukkes, og det gælder i princippet for alle modeller, hvis træning du ikke kan efterprøve.
- **Virksomhedens politik.** Mange virksomheder og myndigheder har en politik om ikke at bruge teknologi fra bestemte lande. Det er en forretningsbeslutning, ikke en teknisk. Spørg altid.

**Kildekritik.** CAISI-rapporten er lavet af den amerikanske regering på opdrag fra en politisk handlingsplan om AI, og den sammenligner kinesiske modeller med amerikanske konkurrenter. Det gør den ikke forkert, men det er en part i sagen. Læs den som et input, ikke som en dom.

**Mit råd:** Til opgaver som opsummering, klassifikation, udtræk af data og kode er en kinesisk model, der kører lokalt, normalt ikke et større datasikkerhedsproblem end en amerikansk. Til opgaver, hvor holdninger, politik, historie eller samfundsforhold indgår, og på arbejdspladser med en politik på området, vælger vi en model fra EU eller USA.

### Din egen computer og virksomhedens server

**Ollama lytter kun på din egen computer.** Som standard svarer Ollama kun på adressen `127.0.0.1:11434`, altså fra den computer, den kører på. Ændrer man indstillingen `OLLAMA_HOST` til `0.0.0.0`, kan alle på netværket, og måske hele internettet, bruge modellen uden adgangskode. Sikkerhedsforskere fra SentinelOne og Censys fandt i januar 2026 omkring 175.000 Ollama-servere, der var åbne mod internettet på den måde. Ændr aldrig den indstilling på en bærbar, og på en arbejdsplads skal en server altid stå bag en firewall og en adgangskontrol.

**Hent kun modeller fra kendte kilder.** Brug Ollamas eget bibliotek ([ollama.com/library](https://ollama.com/library)) eller officielle udgivere på Hugging Face. En model fra et tilfældigt link kan være ændret.

**Modeller uden sikkerhedsfiltre.** Der findes udgaver af åbne modeller, hvor sikkerhedsfiltrene er fjernet (ofte kaldet "uncensored" eller "abliterated"). De hører ikke hjemme på en arbejdsplads.

**Prompt injection gælder også lokalt.** En lokal model kan narres af instrukser gemt i tekst på samme måde som en stor model, ofte lettere.

## 5. Licenser og lovgivning

### Licenser

Tjek altid licensen, før din arbejdsplads bruger en model kommercielt. Licensen står på modelsiden og kan vises i Ollama med `ollama show <model> --license`.

| Licens | Eksempler | Hvad betyder det? |
|---|---|---|
| **Apache 2.0** | Gemma 4, gpt-oss, Qwen 3.5, Ministral 3, Mistral Small 4, Munin | Må bruges, ændres og videregives, også kommercielt. Krav om at bevare licensteksten |
| **MIT** | DeepSeek, GLM | Meget frit, også kommercielt |
| **Llama Community License** | Llama 3 og Llama 4 | Fri brug under 700 millioner brugere om måneden, krav om "Built with Llama". **De multimodale Llama-modeller (som kan læse billeder) må ikke bruges af personer eller virksomheder med hjemsted i EU.** Rene tekstmodeller som Llama 3.1 og 3.2 3B er ikke omfattet |
| **Gemma Terms of Use** | Ældre Gemma-modeller (Gemma 3) | Egen licens med en liste over forbudte anvendelser. Gemma 4 er skiftet til Apache 2.0 |

### EU's AI-forordning

- **Den, der laver modellen**, har pligter efter forordningens artikel 53, fx dokumentation, en ophavsretspolitik og et resumé af træningsdata. Åbne modeller er fritaget for en del af dokumentationskravene, men ikke for ophavsretspolitikken og træningsresuméet, og fritagelsen falder helt bort for de største modeller med systemisk risiko.
- **Virksomheden, der bruger modellen**, har de samme pligter, uanset om modellen er åben eller lukket. Bruges en åben model i et højrisikosystem, fx til at sortere jobansøgere, gælder reglerne for højrisiko fuldt ud.
- **Persondata.** GDPR gælder stadig, også når data aldrig forlader huset. En lokal model løser problemet med overførsel til tredjelande, men ikke kravene om formål, adgangsstyring, logning og sletning.

## 6. Kvalitet: hvor gode er de?

### Størrelse betyder mest

En models størrelse måles i **parametre**, fx 4B (4 milliarder) eller 20B. Groft sagt:

| Størrelse | Typisk niveau |
|---|---|
| 1-4B | Kan opsummere korte tekster, sortere og svare på simple spørgsmål. Svagt dansk. Laver let fejl i fakta og regler |
| 7-14B | Brugbar til mange kontoropgaver på engelsk og til dels dansk. Stadig tydeligt svagere end Claude |
| 20-35B | Tæt på brugbart til rigtigt arbejde. Kræver en kraftig computer |
| 100B og opefter | Konkurrerer med de lukkede modeller på mange opgaver. Kræver server med flere grafikkort |

De største åbne modeller er i 2026 kommet tæt på de lukkede modeller på mange benchmarks. Men det er ikke de modeller, der kan køre på en bærbar.

### Dansk er en særlig udfordring

Dansk er et lille sprog i træningsdata. Små modeller skriver ofte dansk med engelsk ordstilling, forkerte bøjninger eller norske og svenske ord. Nyere modelfamilier som Gemma 4 og Qwen 3.5 er blevet markant bedre til europæiske sprog, men test altid selv.

**EuroEval** ([euroeval.com](https://euroeval.com), tidligere ScandEval) er en uafhængig benchmark, der måler sprogmodeller på dansk og andre europæiske sprog. Den er det bedste sted at starte, når nogen spørger "hvilken model er bedst til dansk?".

**Munin** er Danish Foundation Models' modeller, eftertrænet specifikt til dansk oven på andre åbne modeller, fx Qwen 3.5. De ligger frit på Hugging Face under Apache 2.0. Se afsnit 7 om, hvornår de giver mening.

### Kvantisering

For at få en model til at fylde mindre gemmes tallene med lavere præcision. Det kaldes **kvantisering**. Ollamas standard er typisk 4-bit (`Q4_K_M`), som fylder omkring en fjerdedel af den fulde model og koster lidt kvalitet. Til de fleste formål er det et godt kompromis.

### Benchmarks og din egen test

Benchmarks fortæller noget om modeller generelt, men ikke om jeres opgave. Det eneste, der virkelig tæller, er din egen test: samme opgave, samme prompt, et facit, og tæl fejlene. Mål altid mod den løsning, I har i dag, og mod en stor lukket model.

Benchmarks samles i ranglister, på engelsk **leaderboards**. De er gode til at finde to eller tre kandidater, før du tester. Afsnit 15 viser, hvilke ranglister der er værd at bruge, og hvordan du læser dem.

## 7. Danske modeller: giver de mening?

Danish Foundation Models (DFM) er et nationalt samarbejde mellem Aarhus Universitet, Københavns Universitet, Syddansk Universitet og Alexandra Instituttet og en del af regeringens strategiske indsats for kunstig intelligens. Projektet udvikler åbne sprogmodeller til dansk og har to familier, der er relevante for danske virksomheder.

### Munin og Mimir

| | Munin 1.0 | Mimir v1 |
|---|---|---|
| **Hvad er det?** | Kendte åbne modeller, der er eftertrænet på dansk | En lille model trænet fra bunden |
| **Bygget på** | Fx Qwen 3.5 9B (Alibaba) og Gemma 4 E4B (Google) | Egen arkitektur (HRM) med 1 milliard parametre |
| **Licens** | Apache 2.0 | Åben, trænet kun på data med lovligt grundlag |
| **Styrke** | Bedre dansk end de oprindelige modeller på tekstopgaver, ifølge DFM | Meget lille og hurtig. DFM angiver, at den konkurrerer med Qwen 3.5 4B og Gemma 4 E2B |
| **Begrænsning** | Munin Qwen 9B læser kun tekst, ikke billeder | Lille model med de begrænsninger, det giver |
| **Sådan kører du den** | Via Hugging Face. Se afsnit 17 | Appen DFM Mimir til iPhone, Windows, Mac og Linux |

### Argumenter for

- **Dansk sprog.** Munin er eftertrænet til at skrive og forstå dansk bedre end de modeller, den bygger på. Det betyder noget i tekst, der sendes til kunder og borgere.
- **Dokumenteret datagrundlag.** DFM lægger vægt på lovligt indhentede danske data og åben dokumentation. Mimir er trænet kun på data med et lovligt grundlag. Det er et stærkt argument over for ledelser og jurister, der spørger til ophavsret og AI-forordningens krav.
- **Dansk forankring.** Modellerne udvikles af danske universiteter og bakkes op af et konsortium med offentlige og private aktører, fx Aarhus Kommune, KL, KOMBIT og ATP. Det taler til den offentlige sektor.
- **Fri licens.** Apache 2.0 tillader kommerciel brug.

### Argumenter imod

- **Bygget oven på udenlandske modeller.** Munin Qwen er stadig en Qwen-model fra Alibaba i bunden, og Munin Gemma er en Google-model. Eftertræningen ændrer sproget, ikke hele modellen. Har din arbejdsplads en politik mod kinesiske modeller, gælder den også her.
- **Udgivernes egne tal.** De resultater, der er offentliggjort, kommer fra DFM selv. Tjek EuroEval, og test på jeres egen opgave.
- **Halter efter.** Når Google eller Alibaba udgiver en ny model, tager det tid, før der kommer en dansk udgave.
- **Sværere at køre.** Munin ligger ikke i Ollamas bibliotek. Udgaverne til Ollama og LM Studio (GGUF) er lavet af privatpersoner, ikke af DFM. Det er en sikkerhedsovervejelse (se afsnit 4).
- **Lille fællesskab.** Få brugere betyder færre erfaringer, færre guider og mindre hjælp, når noget går galt.

### Konklusion

De danske modeller giver mening, når **dansk sprogkvalitet, et dokumenteret datagrundlag eller dansk forankring** vejer tungt, fx i den offentlige sektor eller i virksomheder, der skal kunne forklare, hvad deres AI er trænet på. De er ikke automatisk bedre end den nyeste Gemma eller Qwen. Behandl dem som en kandidat i testen: samme opgave, samme facit, og lad tallene afgøre det.

## 8. Økonomi: hvad koster det?

Modellerne og Ollama er gratis. Det, der koster, er alt det omkring dem.

| Post | Hvad skal med? |
|---|---|
| **Hardware** | En computer eller server med nok hukommelse. Til de større modeller et grafikkort med meget hukommelse eller en Mac med meget samlet hukommelse |
| **Strøm** | En server, der kører døgnet rundt, bruger strøm, også når ingen bruger den |
| **Drift** | Installation, opdatering af modeller og software, sikkerhed, backup, overvågning |
| **Udvikling** | Brugerflade, kobling til virksomhedens systemer, test |
| **Kvalitet** | Flere fejl betyder mere tid til kontrol. Den tid skal regnes med |

### Sådan regner du

Sammenlign altid de samlede omkostninger over 2-3 år med den lukkede løsning:

- **Lokal løsning:** hardware + strøm pr. år + drift i timer × timepris + udvikling
- **Lukket løsning:** licens pr. bruger pr. måned × antal brugere × 12, eller pris pr. brug × forventet forbrug
- **Begge:** tid til kontrol af fejl, og hvad en fejl koster

**Et regneeksempel med fiktive tal:**

| | Lokal server | Lukket tjeneste |
|---|---|---|
| Indkøb | 60.000 kr. (server, engangsbeløb) | 0 kr. |
| Pr. år | Strøm ca. 300 W døgnet rundt = ca. 2.600 kWh × 2,50 kr. = 6.600 kr. Drift 3 timer om måneden × 800 kr. = 28.800 kr. | 20 brugere × 200 kr. × 12 = 48.000 kr. |
| **Tre år i alt** | **ca. 166.000 kr.** | **ca. 144.000 kr.** |

Tallene er eksempler, ikke priser. Pointen er, at den lokale løsning ikke er gratis, og at den ofte kun betaler sig, når der er mange brugere, mange gentagne opgaver, eller når data ikke må forlade huset uanset prisen.

**Ollamas sky** har en gratis plan til let brug og en Pro-plan til 20 dollar om måneden med væsentligt mere forbrug og op til tre skymodeller på én gang. Lokal brug er altid gratis og uden grænse.

## 9. Brug i virksomheder: din arbejdsplads

### Hvornår giver en åben model mening?

**Foreslå en åben model, når**

- data ikke må forlade huset, fx persondata, sundhedsdata, klientdata eller forretningshemmeligheder
- opgaven er afgrænset og gentages mange gange, så licenser pr. bruger bliver dyre
- løsningen skal kunne køre uden internet
- virksomheden har et krav om uafhængighed af amerikanske eller andre udenlandske udbydere
- virksomheden har eller vil købe IT-ressourcer til drift

**Vær forsigtig, når**

- kvaliteten skal være høj, og fejl er dyre
- opgaven kræver godt dansk i tekst, der sendes ud til kunder eller borgere
- virksomheden ikke har nogen til at drive, opdatere og sikre løsningen
- licensen ikke er tjekket
- opgaven kan løses lige så godt med en EU-hostet lukket tjeneste og en databehandleraftale

### Typiske opgaver, der passer til en lokal model

- **Sortering og klassifikation** af mails, henvendelser og fejlmeldinger
- **Udtræk af data** fra fakturaer, formularer og kontrakter til faste felter
- **Opsummering** af interne dokumenter og mødenoter
- **Søgning i egne dokumenter** (RAG, se afsnit 10), fx en intern håndbog
- **Anonymisering** af tekst, før den sendes videre til en større model
- **Første udkast**, som et menneske altid retter

### Tre måder at køre en åben model på i virksomheden

| | Hvor | Godt til | Pas på |
|---|---|---|---|
| **På den enkeltes computer** | Ollama på medarbejderens bærbare | Pilot, test, enkeltpersoner med fortrolige data | Kræver kraftige computere. Svær at styre centralt |
| **På virksomhedens egen server** | En server i huset med Ollama eller et tilsvarende værktøj | Fælles løsning for afdelingen, data bliver i huset | Kræver drift, sikkerhed og en der kan det |
| **Hos en europæisk hostingudbyder** | Leje af grafikkort i et europæisk datacenter | Større modeller uden at købe hardware | Data forlader huset, men bliver i EU. Kræver databehandleraftale |

### Spørgsmål, I skal have svar på internt

1. Hvilke data skal modellen arbejde med, og hvor følsomme er de?
2. Har I en politik om, hvilke AI-tjenester og hvilke lande vi må bruge teknologi fra?
3. Hvor mange skal bruge løsningen, og hvor tit?
4. Hvor gode skal svarene være, og hvad koster en fejl?
5. Hvem i jeres IT kan drive og opdatere en lokal løsning?
6. Skal den kunne køre uden internet?
7. Hvad bruger I i dag, og hvad koster det?

### Sådan griber du en pilot an

1. Vælg én afgrænset opgave med et facit, fx 50 eksempler, hvor dem, der kender opgaven, har sat det rigtige svar.
2. Test 2-3 åbne modeller og en lukket model på de samme eksempler.
3. Tæl fejl og farlige fejl, og mål tiden pr. svar.
4. Regn de samlede omkostninger for begge løsninger.
5. Fremlæg resultatet for ledelsen med tal, ikke med mavefornemmelse.

## 10. Specialiserede modeller

Ikke alle modeller er generelle chatmodeller. Til mange opgaver er en lille, specialiseret model bedre, hurtigere og billigere end en stor generel.

| Type | Hvad gør den? | Eksempler | Hvornår? |
|---|---|---|---|
| **Embedding-modeller** | Laver tekst om til tal, så man kan søge på betydning i stedet for ord | `embeddinggemma`, `nomic-embed-text`, `bge-m3` (mange sprog) | Søgning i egne dokumenter (RAG), find lignende sager, grupper henvendelser |
| **Billedmodeller (vision)** | Læser billeder, skærmbilleder, diagrammer og scannede dokumenter | `gemma4`, `qwen3.5`, `ministral-3` | Udtræk fra scannede fakturaer, beskrivelse af fotos fra en skade |
| **Ræsonnementsmodeller** | Tænker trin for trin før svaret. Bedre til logik, langsommere | `gpt-oss`, `deepseek-r1`, `qwen3.5` med thinking slået til | Beregninger, regler med mange betingelser |
| **Kodemodeller** | Trænet særligt på programmering | Kodeudgaver i Qwen-, Mistral- og DeepSeek-familierne | Kodehjælp, når koden ikke må forlade huset |
| **Tale til tekst** | Laver lyd om til tekst | Voxtral fra Mistral (åben, Apache 2.0) | Transskribering af møder og interviews. Kører ikke i Ollama, men i andre værktøjer |
| **Danske modeller** | Eftertrænet på dansk | Munin (Danish Foundation Models), Mimir (lille model til telefon og computer i appen DFM Mimir) | Når dansk sprog er det vigtigste |
| **Meget små modeller** | Under 1-2B, kører næsten overalt | `qwen3.5:0.8b`, `gemma4:e2b` | Simpel sortering, ja/nej-spørgsmål, telefoner og små computere |

### RAG: når modellen skal kende jeres egne dokumenter

RAG (retrieval-augmented generation) betyder, at man først finder de relevante afsnit i virksomhedens egne dokumenter med en embedding-model og derefter giver dem til sprogmodellen sammen med spørgsmålet. Så kan en lille lokal model svare på spørgsmål om en håndbog, den aldrig er trænet på. Det er en af de mest efterspurgte løsninger med lokale modeller.

## 11. Hardware: RAM og VRAM

Den vigtigste begrænsning for lokale modeller er hukommelse. Hele modellen skal kunne ligge i hukommelsen, mens den svarer.

### Hvad er forskellen?

| | Hvad er det? | Betydning for modeller |
|---|---|---|
| **RAM** | Computerens almindelige arbejdshukommelse | Modellen kan køre her, men processoren regner langsomt |
| **VRAM** | Grafikkortets egen hukommelse | Grafikkortet regner mange gange hurtigere. Passer modellen i VRAM, går det stærkt |
| **Fælles hukommelse (unified memory)** | På Mac med Apple-chip deler processor og grafik den samme hukommelse | En Mac med 16 GB kan bruge en stor del af de 16 GB som "VRAM". Derfor kører Mac'er modeller godt |

Mange bærbare har **intet separat grafikkort**, men et indbygget grafikkort, der låner af den almindelige RAM. Så er det RAM, der tæller, og modellen kører langsommere end på et separat grafikkort.

### Hvor meget har jeg?

- **Windows:** Åbn Jobliste (Ctrl+Shift+Esc) > Ydelse > GPU. "Dedikeret GPU-hukommelse" er VRAM. Står der kun "Delt GPU-hukommelse", har du ikke et separat grafikkort.
- **Mac:** Æble-menuen > Om denne Mac. Hukommelsen er fælles.

### Hvad fylder en model?

En model fylder groft sagt:

**antal milliarder parametre × antal bit ÷ 8 = GB**

Med Ollamas og LM Studios standard på 4 bit bliver det ca. et halvt GB pr. milliard parametre, plus lidt ekstra. Googles egne tal for Gemma 4 i 4-bit viser det:

| Model | Vægte i 4-bit | Passer i |
|---|---|---|
| Gemma 4 E2B | 2,9 GB | 4 GB VRAM eller 8 GB RAM |
| Gemma 4 E4B | 4,5 GB | 6-8 GB VRAM eller 16 GB RAM |
| Gemma 4 12B | 6,7 GB | 8-12 GB VRAM eller 16 GB RAM |
| Gemma 4 26B A4B | 14,4 GB | 16-24 GB VRAM eller 32 GB RAM |
| Gemma 4 31B | 17,5 GB | 24 GB VRAM eller 32 GB RAM |

### Det, der kommer oveni

- **Konteksten.** Modellen skal huske samtalen og de dokumenter, du giver den (kaldet KV-cache). Jo længere tekst, jo mere hukommelse. Ved meget lange dokumenter kan det koste flere GB ekstra. Hold konteksten nede, hvis computeren er lille.
- **Styresystemet og dine andre programmer.** Lad 2-4 GB være fri.
- **MoE-modeller** (fx Gemma 4 26B A4B og gpt-oss) bruger kun en del af parametrene til hvert ord. De er hurtigere, men **hele modellen skal stadig ligge i hukommelsen**.

### Når modellen ikke passer i VRAM

Er modellen større end grafikkortets hukommelse, lægger Ollama og LM Studio en del af den i almindelig RAM (kaldet **offload**). Den kører stadig, men meget langsommere. I Ollama viser `ollama ps`, hvor meget der kører på grafikkortet (GPU) og på processoren (CPU). I LM Studio viser modelsøgningen, om modellen kan ligge helt på grafikkortet, og du kan selv justere, hvor meget der lægges der.

### Tommelfingerregel

| VRAM eller fælles hukommelse til rådighed | Modelstørrelse i 4-bit |
|---|---|
| Ingen GPU, 8 GB RAM | 1-4B, langsomt |
| 4-6 GB | op til ca. 4B |
| 8 GB | op til ca. 8-9B |
| 12-16 GB | op til ca. 14B, og gpt-oss:20b |
| 24 GB | op til ca. 30B |
| 48-80 GB | 70B og de store MoE-modeller som gpt-oss:120b |

På en arbejdsplads betyder det: en almindelig kontorcomputer kan køre små modeller til test. En løsning, flere skal bruge dagligt, kræver typisk en server eller arbejdsstation med et grafikkort med mindst 24 GB VRAM, eller en Mac med meget fælles hukommelse.

## 12. Ollama: sådan kører du modeller lokalt

**Ollama** er et gratis program (MIT-licens), der gør det let at hente og køre åbne modeller på Windows, Mac og Linux. Det samler det tekniske i ét program: hent modellen, start den, og chat med den.

Ollama består af tre dele:

- **Appen** med et chatvindue, hvor du vælger model nederst og skriver som i Claude.
- **Kommandolinjen** (terminalen), hvor du skriver fx `ollama run gemma4:e2b`.
- **Et API** på adressen `http://localhost:11434`, så andre programmer kan bruge modellen. Det er det, man bygger løsninger på.

### Andre værktøjer

| Værktøj | Hvad er det? |
|---|---|
| **LM Studio** | Gratis program med grafisk brugerflade til at finde, hente og køre modeller. Lukket kildekode. Se afsnit 14 |
| **Jan** | Grafisk program som LM Studio, men open source (AGPL-3.0) |
| **Open WebUI** | En brugerflade i browseren, der ligner ChatGPT og kan kobles på Ollama. Bruges ofte, når en hel afdeling skal dele én server |
| **llama.cpp** | Motoren under mange af værktøjerne. Til udviklere |
| **vLLM** | Til servere, der skal betjene mange brugere på én gang |

Denne vejledning gennemgår Ollama (afsnit 13) og LM Studio (afsnit 14). Du kan vælge det ene, det andet eller begge.

## 13. Installation af Ollama

### Hvad kræver det?

| Hukommelse (RAM) | Hvad kan du køre? |
|---|---|
| **8 GB** | Små modeller på 1-4B, fx `gemma3:4b`, `llama3.2:3b`, `qwen3.5:2b`. Brug Ollamas sky som supplement |
| **16 GB** | Modeller op til ca. 9B, fx `qwen3.5:9b`, `ministral-3:8b`, `gemma4:e4b`, og med lidt luft `gpt-oss:20b` |
| **32 GB eller mere** | Modeller på 20-30B, fx `gemma4:26b`, `gemma4:31b` |

Find din RAM: **Windows:** Indstillinger > System > Om. **Mac:** Æble-menuen > Om denne Mac. Har du et separat grafikkort, betyder dets hukommelse (VRAM) endnu mere. Se afsnit 11.

Lad altid 2-4 GB være til resten af computeren. En Mac med Apple-chip kører modellerne godt, fordi hukommelsen er fælles for processor og grafik. En Windows-computer uden grafikkort kan køre modellerne, men langsommere.

Diskplads: hver model fylder 2-20 GB. Sørg for mindst 10 GB fri plads.

### Windows

Kræver Windows 10 version 22H2 eller nyere.

1. Gå til **[ollama.com/download](https://ollama.com/download)**, og hent installationsfilen `OllamaSetup.exe`.
2. Kør filen. Den kræver ikke administratorrettigheder og installerer i din egen brugermappe.
3. Når installationen er færdig, kører Ollama i baggrunden. Du ser et lama-ikon ved uret nederst til højre.
4. Åbn **Ollama-appen** fra Start-menuen for at bruge chatvinduet, eller åbn **PowerShell** eller **Kommandoprompt** for at bruge terminalen.
5. Tjek, at det virker: skriv `ollama --version` i terminalen. Du får et versionsnummer.

Modellerne gemmes i mappen `%HOMEPATH%\.ollama\models`. Vil du gemme dem et andet sted, fx på et drev med mere plads, så opret miljøvariablen `OLLAMA_MODELS` med den nye sti, og genstart Ollama.

### Mac

1. Gå til **[ollama.com/download](https://ollama.com/download)**, og hent udgaven til macOS.
2. Åbn filen, og træk **Ollama** over i mappen **Programmer**.
3. Start Ollama fra Programmer. Godkend, hvis macOS spørger, om du vil åbne et program hentet fra internettet.
4. Du ser et lama-ikon i menulinjen øverst. Åbn appen for chatvinduet, eller åbn **Terminal** for kommandolinjen.
5. Tjek, at det virker: skriv `ollama --version` i Terminal.

Modellerne gemmes i mappen `~/.ollama/models`.

### Linux

Kør i en terminal:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Hold Ollama lokal

Vil du være sikker på, at intet sendes til Ollamas sky, så log ikke ind (`ollama signin`), og brug ikke modeller med `-cloud` i navnet. Ollama kan også sættes til kun at køre lokalt. Se afsnittet om cloud i Ollamas dokumentation på [docs.ollama.com](https://docs.ollama.com).

### Opdatering og afinstallation

- **Opdatering:** Ollama giver selv besked om nye versioner. Nye modeller kræver ofte en ny version af Ollama, så opdater, hvis en model ikke vil starte.
- **Afinstallation på Windows:** Indstillinger > Apps > Ollama > Afinstaller. Modellerne i `.ollama` slettes ikke automatisk, så slet mappen bagefter, hvis du vil have pladsen igen.
- **Afinstallation på Mac:** Træk Ollama fra Programmer til papirkurven, og slet mappen `~/.ollama`.

## 14. LM Studio: alternativet med grafisk brugerflade

**LM Studio** er et gratis program til Windows, Mac og Linux, der gør det samme som Ollama: henter og kører åbne modeller lokalt. Forskellen er, at alt foregår i et grafisk program. Du skal aldrig bruge terminalen, og du kan søge efter modeller direkte i programmet. For brugere, der ikke er vant til kommandolinjen, er det ofte den letteste vej ind.

Du kan vælge det ene, det andet eller begge. Modellerne er de samme.

### Ollama eller LM Studio?

| | Ollama | LM Studio |
|---|---|---|
| **Brugerflade** | Enkelt chatvindue plus terminal | Fuld grafisk app med modelsøgning, chat og indstillinger |
| **Find modeller** | Ollamas eget bibliotek. Skriv navnet | Søg i hele Hugging Face fra programmet, fx efter "munin" |
| **Passer modellen?** | Du skal selv vide det | Programmet viser et skøn over, om modellen kan køre på din computer |
| **Chat med dokumenter** | Ikke i den simple app | Ja, du kan vedhæfte dokumenter og chatte med dem offline |
| **Mac med Apple-chip** | Hurtig | Kan bruge Apples egen motor MLX, som ofte er endnu hurtigere |
| **API til andre programmer** | `http://localhost:11434` | `http://localhost:1234`, kompatibel med OpenAI's API |
| **Server og automatisering** | Bygget til det. Kører i baggrunden | Muligt, men programmet er først og fremmest til skrivebordet |
| **Licens** | Open source (MIT) | **Gratis, men lukket kildekode** (proprietær), udviklet af Element Labs |
| **Brug på arbejdet** | Gratis | Gratis siden juli 2025, ingen licens eller formular |
| **Sky** | Har en valgfri sky (`-cloud`-modeller) | Ingen sky. Kun lokal kørsel |

**Valget i praksis:** LM Studio er den letteste måde at vise kolleger en lokal model på en almindelig computer. Men programmet er ikke open source, så ingen udenfor kan efterprøve koden. På arbejdspladser med krav om open source, revision af kode eller digital suverænitet er Ollama (MIT) det sikre valg. Vil I have en grafisk brugerflade med åben kildekode, så se på **Jan** ([jan.ai](https://jan.ai), AGPL-3.0) eller **Open WebUI** oven på Ollama.

### Hvad kræver det?

- **Mac:** Apple-chip (M1 eller nyere) og en nyere udgave af macOS. Mac'er med Intel-processor understøttes ikke.
- **Windows:** En processor, der understøtter AVX2 (de fleste fra de seneste ti år), eller en ARM-computer med Snapdragon X.
- **Hukommelse:** LM Studio anbefaler 16 GB RAM. Med 8 GB kan du køre modeller på 3-4B.
- **Diskplads:** Som Ollama. Hver model fylder 2-20 GB.

### Installation

1. Gå til **[lmstudio.ai](https://lmstudio.ai)**, og hent udgaven til dit styresystem.
2. **Windows:** Kør installationsfilen, og følg guiden. **Mac:** Åbn filen, og træk LM Studio over i Programmer.
3. Start LM Studio. Første gang viser programmet en kort introduktion. Spring forslaget om at hente en model over, hvis du vil vælge selv.

### Din første model

1. Klik på **forstørrelsesglasset** (Discover) i menuen til venstre.
2. Søg efter en model, fx `gemma 4` eller `qwen3.5`.
3. Vælg en udgave fra en kendt udgiver, fx `lmstudio-community`, `google` eller `unsloth`. Se på mærkerne ved hver fil: LM Studio viser, om den kan køre helt på dit grafikkort, delvist, eller sandsynligvis er for stor.
4. Vælg en 4-bit-fil (`Q4_K_M`), og klik **Download**.
5. Gå til **Chat**, og vælg modellen i menuen øverst. Vent, til den er indlæst.
6. Skriv testprompten fra afsnit 17.

På Mac kan du vælge en **MLX**-udgave i stedet for GGUF. Den er lavet til Apples chip og er ofte hurtigere.

### Nyttige indstillinger

Når du vælger en model, kan du åbne indstillingerne for indlæsning:

- **GPU Offload:** Hvor stor en del af modellen der lægges på grafikkortet. Højere er hurtigere, så længe der er plads. Se afsnit 11 om VRAM.
- **Context Length:** Hvor meget tekst modellen kan huske. Højere kræver mere hukommelse. Start med 4.000-8.000.
- **Temperature** (i chatten): Lav (0,1-0,3) til faktuelle opgaver, højere til idéer.

### Chat med dine egne dokumenter

Du kan vedhæfte et dokument (fx PDF eller Word) i chatten. LM Studio finder de relevante afsnit og giver dem til modellen, alt sammen på computeren. Det er en enkel udgave af RAG (se afsnit 10). Brug fiktive eller anonymiserede dokumenter, når du tester.

### En dansk model i LM Studio

Fordi LM Studio søger i hele Hugging Face, er det den letteste måde at prøve Munin:

1. Søg efter `munin` i Discover.
2. Vælg en GGUF-udgave, fx `munin-qwen3.5-9B-GGUF`. Bemærk, at udgaverne til LM Studio er lavet af privatpersoner, ikke af Danish Foundation Models selv. Se afsnit 7.
3. Kræver ca. 16 GB RAM eller 8 GB VRAM.

### Lokal server

Under **Developer** kan du starte en lokal server på `http://localhost:1234`. Den taler samme sprog som OpenAI's API, så værktøjer, der kan bruge ChatGPT via API, kan pege på din lokale model i stedet. Det er til dem, der vil bygge noget, og ikke nødvendigt for at komme i gang.

### Hvor ligger modellerne?

Modeller til LM Studio ligger som almindelige filer i mappen `.lmstudio/models` i din brugermappe, sorteret efter udgiver og model. I programmet finder du dem under **My Models**.

**Bemærk:** Ollama og LM Studio deler ikke modeller. Bruger du begge, fylder modellerne to gange på disken.

## 15. Leaderboards: sådan finder du den rigtige model

På Hugging Face ligger der så mange modeller, at ingen kan overskue dem. Et **leaderboard** er en rangliste, hvor mange modeller er målt på de samme test. Brug ranglisterne til at finde to eller tre kandidater. Selve valget træffer du først, når du har testet dem på jeres opgave.

*Tjekket 10. november 2026. Ranglisterne ændrer sig fra uge til uge, så vi nævner med vilje ikke, hvem der ligger nummer 1.*

### Start med tre spørgsmål

Før du åbner en rangliste, skal du vide:

1. **Hvad er opgaven?** Tekst og chat, dansk tekst, søgning i dokumenter, kode eller billeder. Der findes ikke én bedste model, kun en bedste model til en opgave.
2. **Hvor meget hukommelse er der?** Det afgør, hvor stor en model du kan køre. Se afsnit 11.
3. **Hvad må I bruge?** Licens og oprindelsesland sorterer ofte flere kandidater fra. Se afsnit 4 og 5.

### Hvilken rangliste til hvad?

| Dit spørgsmål | Rangliste | Hvad måler den? | Sådan bruger du den |
|---|---|---|---|
| Hvilken åben model er dygtigst i min størrelse? | [Artificial Analysis, åbne modeller](https://artificialanalysis.ai/models/open-source/small) | Et samlet tal (Intelligence Index) på tværs af en række test, plus en graf over dygtighed mod størrelse | Vælg størrelsesklasse først: Tiny (op til 4B), Small (4-40B), Medium (40-150B) eller Large (over 150B). Det er her, du starter |
| Hvilken model er bedst til dansk? | [EuroEval](https://euroeval.com) | Forståelse og skrivning på dansk og andre europæiske sprog | Vælg den danske rangliste. Den eneste af de store, der ikke kun måler engelsk. Se også afsnit 6 |
| Hvilken model foretrækker mennesker? | [Arena](https://arena.ai) (tidligere LMArena og Chatbot Arena) | Blindtest: brugere får to svar uden at vide, hvem der har skrevet dem, og vælger det bedste | Filtrér på licens for kun at se åbne modeller. Viser oplevet kvalitet, ikke om svaret er rigtigt |
| Hvilken embedding-model til søgning i dokumenter? | [MTEB](https://huggingface.co/spaces/mteb/leaderboard) | Embedding-modeller på søgning, gruppering og klassifikation | Se på fanen Retrieval, og vælg en flersproget eller skandinavisk test. Nummer 1 er ofte for stor til en bærbar |
| Kan modellen køre på min computer? | [Hugging Face, hardwareindstillinger](https://huggingface.co/settings/hardware) | Sammenligner filstørrelsen med din hukommelse | Angiv din computer én gang. På modelsider med GGUF-filer viser et panel derefter, hvilke udgaver der passer. LM Studio viser det samme i sin søgning (afsnit 14) |
| Hvad bruger andre? | [Ollamas bibliotek](https://ollama.com/library) og Hugging Face sorteret efter "Trending" | Antal hentninger | Godt til at se, hvad der er afprøvet og nemt at få hjælp til. Popularitet er ikke det samme som kvalitet |

**Størrelsesklasserne oversat til computere:** Tiny passer til en computer med 8 GB RAM. Den nederste del af Small (op til ca. 9-14B) passer til 16 GB, og resten af Small kræver 24-32 GB eller et stort grafikkort. Medium og Large er server-modeller. Se tommelfingerreglen i afsnit 11.

### Fem ting, ranglisterne ikke fortæller

1. **De måler den fulde model, ikke din udgave.** Testene køres typisk på udbyderens servere i fuld præcision. Den 4-bit-udgave, du kører i Ollama eller LM Studio, er lidt svagere, og udgaver under 4 bit er mærkbart svagere.
2. **De måler næsten kun engelsk.** En model kan ligge højt og stadig skrive dårligt dansk. Tjek altid EuroEval, når opgaven er på dansk.
3. **Toppen af listen kan ikke køre på en bærbar.** De modeller, der omtales som "den bedste åbne model", er server-modeller. Filtrér på størrelse, før du ser på placeringen.
4. **Tallene kan ikke sammenlignes over tid.** Ranglisterne skifter test og vægtning. Artificial Analysis udgav version 5 af sit indeks i slutningen af oktober 2026, og tal fra før og efter kan ikke sammenlignes. Skriv altid datoen, når du viser en placering til kolleger eller ledelse.
5. **De kender ikke jeres opgave.** En model, der er god til matematik og kode, er ikke nødvendigvis god til at sortere fejlmeldinger. Din egen test afgør det (afsnit 6 og 9).

**Pas på forældede og købte lister.** Hugging Face havde tidligere sin egen rangliste, Open LLM Leaderboard. Den blev stoppet i marts 2025 og findes kun som arkiv, men mange artikler henviser stadig til den. Mange sider med titler som "de bedste modeller i 2026" er skrevet for at sælge et produkt. Gå til de ranglister, der står i tabellen, og tjek datoen.

### Fra rangliste til kort liste

1. Beskriv opgaven og sproget i én sætning.
2. Find computerens hukommelse, og vælg størrelsesklasse (afsnit 11).
3. Åbn Artificial Analysis for den størrelsesklasse, og notér de fem øverste åbne modeller. Skal du bruge en embedding-model, så brug MTEB i stedet.
4. Er opgaven på dansk, så slå de fem op i EuroEval, og stryg dem, der ligger lavt.
5. Tjek licens og oprindelsesland (afsnit 4 og 5), og stryg dem, I ikke må bruge.
6. Tjek, at modellen findes i Ollamas bibliotek eller som GGUF fra en kendt udgiver, og at den passer på computeren.
7. Test de to eller tre, der er tilbage, på jeres egne eksempler med et facit (afsnit 9).

### Et eksempel

En virksomhed vil sortere danske kundehenvendelser på medarbejdernes bærbare med 16 GB RAM og har en politik mod kinesisk teknologi.

- **Opgave og sprog:** klassifikation af dansk tekst.
- **Størrelse:** 16 GB RAM giver modeller op til ca. 9B, altså den nederste del af Small.
- **Kandidater:** Ranglisten og oversigten i afsnit 16 peger på fx `gemma4:e4b`, `qwen3.5:9b` og `ministral-3:8b`.
- **Dansk:** Slå dem op i EuroEval. Overvej også Munin (afsnit 7).
- **Licens og land:** Alle tre er Apache 2.0, men `qwen3.5:9b` er kinesisk og udgår. Det samme gælder Munin-udgaven, der bygger på Qwen.
- **Test:** `gemma4:e4b` og `ministral-3:8b` testes på 50 henvendelser med facit, sammen med en stor lukket model som sammenligning.

Det tager under en time at nå fra spørgsmålet til en kort liste. Resten af tiden skal bruges på testen.

## 16. Oversigt over modeller

Et udvalg af modeller, der kører i Ollama og er relevante for arbejdet i en almindelig virksomhed. Listen er et øjebliksbillede. Brug fremgangsmåden i afsnit 15 til at tjekke, om der er kommet bedre kandidater. Størrelser er Ollamas standardudgave (typisk 4-bit) og omtrentlige. Tjek altid modelsiden på [ollama.com/library](https://ollama.com/library).

| Model | Fra | Licens | Størrelser i Ollama | Kræver ca. | Billeder | Godt til |
|---|---|---|---|---|---|---|
| **Gemma 4** | Google, USA | Apache 2.0 | `e2b` (7 GB), `e4b` (10 GB), `26b` (18 GB), `31b` (20 GB) | 8 / 16 / 24 / 32 GB | Ja | Bedste allround-familie på almindelig hardware. God til europæiske sprog |
| **Gemma 3** | Google, USA | Gemma Terms | `4b` (3 GB), `12b`, `27b` | 8 GB og op | Ja | Let og velkendt |
| **Qwen 3.5** | Alibaba, Kina | Apache 2.0 | `0.8b`, `2b` (3 GB), `4b`, `9b` | 4 / 8 / 8 / 16 GB | Ja | Stærk for sin størrelse, også til værktøjer og ræsonnement |
| **gpt-oss** | OpenAI, USA | Apache 2.0 | `20b` (ca. 14 GB), `120b` | 16 GB / 80 GB | Nej | Ræsonnement og logik. Bedste "store" model til en 16 GB-maskine |
| **Ministral 3** | Mistral, Frankrig | Apache 2.0 | `3b` (3 GB), `8b` (6 GB), `14b` (9 GB) | 6 / 10 / 14 GB | Ja | Europæisk alternativ. Godt valg, når I vil have en model fra EU |
| **Llama 3.2 / 3.1** | Meta, USA | Llama Community | `3.2:3b` (2 GB), `3.1:8b` (5 GB) | 8 / 16 GB | Nej | Velkendte, stabile tekstmodeller |
| **DeepSeek R1** | DeepSeek, Kina | MIT | Små udgaver fra 1.5b og op | 8 GB og op | Nej | Ræsonnement. Se afsnit 4 om Kina |
| **Munin** | Danish Foundation Models, Danmark | Apache 2.0 | Ikke i Ollamas bibliotek. På Hugging Face, GGUF fra privatpersoner. Lettest i LM Studio | 16 GB (9B-udgaven) | Nej | Dansk tekst |
| **embeddinggemma** | Google, USA | Gemma Terms | ca. 0,6 GB | 4 GB | Nej | Embeddings til søgning og RAG |

**Mistral Small 4** (Apache 2.0, 119B parametre) og de største modeller fra Qwen, DeepSeek, GLM og Kimi er server-modeller. De kører ikke på en bærbar, men er relevante, når en virksomhed vil have en stor åben model på egen server eller hos en europæisk hostingudbyder.

### Vores anbefaling: hvor skal du starte?

| Din computer | Start med | Prøv derefter |
|---|---|---|
| 8 GB RAM | `gemma3:4b` eller `llama3.2:3b` | `qwen3.5:2b`, `ministral-3:3b`, og `gpt-oss:20b-cloud` i skyen |
| 16 GB RAM | `llama3.1:8b` | `gemma4:e4b`, `qwen3.5:9b`, `ministral-3:8b`, `gpt-oss:20b` |
| 32 GB RAM eller mere | `gemma4:e4b` | `gemma4:26b` eller `gemma4:31b` |

## 17. Installation og kørsel af de enkelte modeller

Alle modeller hentes og startes på samme måde:

```text
ollama run <modelnavn>:<størrelse>
```

Første gang henter Ollama modellen. Det kan tage flere minutter. Derefter starter den med det samme, også uden internet. Vil du kun hente modellen uden at starte den, så brug `ollama pull` i stedet for `ollama run`.

I appens chatvindue vælger du modellen i menuen nederst. Er den ikke hentet endnu, hentes den, når du sender den første besked.

**Testprompt til alle modeller.** Brug den samme prompt, så du kan sammenligne:

```text
Forklar på dansk med højst fem linjer, hvad en ledelsesrapport er,
og giv et eksempel fra en mindre virksomhed.
```

Læg mærke til: Hvor hurtigt svarer den? Er dansken korrekt? Er indholdet rigtigt?

### Gemma 4 (Google)

```text
ollama run gemma4:e2b     # 8 GB RAM
ollama run gemma4:e4b     # 16 GB RAM, standardudgaven
ollama run gemma4:26b     # 24-32 GB RAM
ollama run gemma4:31b     # 32 GB RAM eller mere
```

- **Godt til:** allround-opgaver, opsummering, billeder, værktøjer. Kan tænke trin for trin.
- **Billeder:** Træk et billede ind i appens chatvindue, eller skriv stien til billedet i terminalen: `ollama run gemma4:e4b "Beskriv billedet C:\Users\dig\Billeder\faktura.png"`
- **Pas på:** `e4b` fylder ca. 10 GB at hente. "E" betyder effektive parametre, så modellen fylder mere i hukommelsen, end navnet antyder.

### Gemma 3 (Google)

```text
ollama run gemma3:4b
```

- **Godt til:** første test på en 8 GB-maskine.
- **Pas på:** ældre end Gemma 4 og har sin egen licens (Gemma Terms of Use).

### Qwen 3.5 (Alibaba)

```text
ollama run qwen3.5:2b     # 8 GB RAM
ollama run qwen3.5:4b     # 8-16 GB RAM
ollama run qwen3.5:9b     # 16 GB RAM
```

- **Godt til:** meget for sin størrelse, værktøjer, billeder, ræsonnement.
- **Thinking:** Modellen kan tænke højt før svaret. Det giver bedre svar, men tager længere tid. I terminalen kan du slå det fra med `/set nothink` og til igen med `/set think`.
- **Pas på:** kinesisk ophav. Se afsnit 4, og tjek jeres egen politik.

### gpt-oss (OpenAI)

```text
ollama run gpt-oss:20b          # lokalt, 16 GB RAM
ollama run gpt-oss:20b-cloud    # i Ollamas sky, kræver ollama signin
```

- **Godt til:** logik, beregninger, regler med mange betingelser.
- **Pas på:** På en maskine med præcis 16 GB er der lidt luft, så luk andre programmer. Skyudgaven sender data til Ollamas servere.
- **Skyen:** Skriv `ollama signin`, og opret en gratis konto på [ollama.com](https://ollama.com). Den gratis plan er til let brug, og grænserne nulstilles løbende.

### Ministral 3 (Mistral)

```text
ollama run ministral-3:3b       # 8 GB RAM
ollama run ministral-3:8b       # 16 GB RAM
ollama run ministral-3:14b      # 16 GB RAM eller mere
```

- **Godt til:** når I vil have en europæisk model. Kan læse billeder.
- **Tip:** Mistral anbefaler en lav temperatur til faktuelle opgaver. I terminalen: `/set parameter temperature 0.15`.

### Llama 3.2 og 3.1 (Meta)

```text
ollama run llama3.2:3b          # 8 GB RAM
ollama run llama3.1:8b          # 16 GB RAM
```

- **Godt til:** stabile tekstmodeller med stor udbredelse.
- **Pas på:** Llama-licensen. De rene tekstmodeller må bruges i EU, men de multimodale Llama-modeller må ikke bruges af virksomheder med hjemsted i EU.

### DeepSeek R1 (DeepSeek)

```text
ollama run deepseek-r1:8b
```

- **Godt til:** at se, hvordan en ræsonnementsmodel tænker trin for trin.
- **Pas på:** De små udgaver er "destillerede": en mindre model, fx Qwen eller Llama, der er trænet til at efterligne DeepSeek. Kinesisk ophav, se afsnit 4.

### Munin (Danish Foundation Models)

Munin ligger ikke i Ollamas eget bibliotek, men på Hugging Face under organisationen `danish-foundation-models`, fx `munin-qwen3.5-9B` og `munin-gemma4-e4b`. DFM udgiver ikke selv GGUF-udgaver, som Ollama og LM Studio bruger. Der findes udgaver lavet af privatpersoner, fx `mortenzeiner/munin-qwen3.5-9B-GGUF`.

**Letteste vej:** Brug LM Studio, og søg efter `munin` (se afsnit 14).

**I Ollama** kan du køre en GGUF-udgave direkte fra Hugging Face:

```text
ollama run hf.co/mortenzeiner/munin-qwen3.5-9B-GGUF
```

Kræver ca. 16 GB RAM. Tjek på modellens side, hvilke filer der findes, og vælg en 4-bit-udgave (`Q4_K_M`), hvis der er flere.

- **Godt til:** dansk tekst. Sammenlign den med `qwen3.5:9b` på samme opgave, så ser du, hvad eftertræningen giver.
- **Pas på:** udgaven er ikke lavet af DFM selv, og Munin Qwen bygger på en kinesisk model. Se afsnit 7.

**Mimir** kører du nemmest i appen **DFM Mimir** fra Danish Foundation Models til iPhone, Windows, Mac og Linux. Den bruger en særlig arkitektur, som Ollama og LM Studio ikke nødvendigvis understøtter.

### embeddinggemma (Google)

```text
ollama pull embeddinggemma
```

En embedding-model svarer ikke på spørgsmål. Den bruges af andre programmer via Ollamas API til at lave søgning på betydning. Du skal ikke chatte med den.

## 18. Kommandoer på én side

| Kommando | Hvad gør den? |
|---|---|
| `ollama run gemma4:e2b` | Henter modellen, hvis den mangler, og starter en chat |
| `ollama pull gemma4:e2b` | Henter modellen uden at starte den |
| `ollama list` | Viser de modeller, du har hentet, og hvor meget de fylder |
| `ollama ps` | Viser, hvilke modeller der kører lige nu, og om de bruger grafikkort eller processor |
| `ollama stop gemma4:e2b` | Stopper en model, så hukommelsen bliver fri |
| `ollama rm gemma4:e2b` | Sletter en model fra disken |
| `ollama show gemma4:e2b` | Viser detaljer om modellen: størrelse, kontekst og funktioner |
| `ollama show gemma4:e2b --license` | Viser modellens licens |
| `ollama signin` | Logger ind på Ollamas sky (kun nødvendigt for skymodeller) |
| `ollama --version` | Viser, hvilken version af Ollama du har |

**Inde i en chat i terminalen:**

| Kommando | Hvad gør den? |
|---|---|
| `/bye` | Afslutter chatten |
| `/clear` | Glemmer samtalen indtil nu |
| `/set nothink` og `/set think` | Slår modellens tænkning fra og til (hvis modellen kan tænke) |
| `/set parameter temperature 0.2` | Gør svarene mere ensartede. Højere tal giver mere varierede svar |
| `/show info` | Viser oplysninger om den model, du chatter med |
| `"""` | Start og slut på en tekst over flere linjer, fx når du indsætter meldinger |

**Ollamas API** (til dem, der vil se, hvordan andre programmer bruger modellen):

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "gemma4:e2b",
  "prompt": "Skriv en kort hilsen på dansk",
  "stream": false
}'
```

## 19. Fejlfinding

| Problem | Løsning |
|---|---|
| `ollama` genkendes ikke i terminalen | Luk terminalen, og åbn en ny. Virker det stadig ikke, så genstart computeren efter installationen |
| Modellen svarer meget langsomt | Modellen er for stor til din computer. Skriv `ollama ps`: står der "100% CPU", kører den uden grafikkort. Prøv en mindre model |
| Computeren fryser eller bliver meget varm | For stor model. Stop den med `ollama stop`, og vælg en mindre. Luk andre programmer |
| "model requires more system memory" | Modellen kan ikke være i hukommelsen. Vælg en mindre størrelse |
| En ny model vil ikke starte | Opdater Ollama. Nye modeller kræver ofte en nyere version |
| Download går i stå | Prøv igen med samme kommando. Ollama fortsætter, hvor den slap |
| Modellen svarer på engelsk | Skriv i prompten: "Svar altid på dansk." Små modeller glemmer det, så gentag det i hver prompt |
| Modellen gentager sig selv eller svarer forkert | Start en ny chat med `/clear`. Lange samtaler forvirrer små modeller |
| **LM Studio:** modellen er rød eller "likely too large" i søgningen | Den passer ikke på din computer. Vælg en mindre model eller en mindre fil (fx `Q4` i stedet for `Q8`) |
| **LM Studio:** modellen indlæses ikke | Sænk **Context Length** og **GPU Offload** i indstillingerne for indlæsning, og prøv igen |
| **LM Studio** starter ikke på en ældre Mac | LM Studio kræver en Mac med Apple-chip. Brug Ollama i stedet |

## 20. Ordliste

| Ord | Betydning |
|---|---|
| **Parametre** | De tal, modellen har lært. 4B betyder 4 milliarder. Flere parametre giver normalt en klogere, men større og langsommere model |
| **Vægte** | Filen med parametrene. Det er den, du henter |
| **Open weights** | Vægtene er frie, men træningsdata er det ikke |
| **Kvantisering** | Tallene gemmes med lavere præcision, så modellen fylder mindre. 4-bit er standard i Ollama |
| **GGUF** | Det filformat, Ollama og llama.cpp bruger til modeller |
| **Kontekst** | Hvor meget tekst modellen kan have i hovedet på én gang, målt i tokens |
| **Token** | Et ordstykke. På dansk svarer et ord typisk til 1-2 tokens |
| **MoE (mixture of experts)** | En model, hvor kun en del af parametrene bruges til hvert ord. Hurtigere, men skal stadig ligge helt i hukommelsen |
| **Thinking / ræsonnement** | Modellen skriver sine tanker, før den svarer. Bedre svar, længere tid |
| **Embedding** | Tekst lavet om til tal, så man kan søge på betydning |
| **RAG** | Modellen får relevante uddrag fra egne dokumenter med i prompten |
| **Destilleret model** | En lille model, der er trænet til at efterligne en stor |
| **Finjustering** | Efteruddannelse af en model på egne data |
| **Inferens** | At køre modellen, altså at få den til at svare |
| **API** | En adresse, hvor andre programmer kan sende spørgsmål til modellen |
| **VRAM** | Grafikkortets egen hukommelse. Modeller kører hurtigst, når de ligger helt i VRAM |
| **Fælles hukommelse** | På Mac med Apple-chip deler processor og grafik hukommelsen (unified memory) |
| **Offload** | Når en del af modellen lægges i almindelig RAM, fordi den ikke kan være i VRAM. Langsommere |
| **KV-cache** | Den hukommelse, modellen bruger til at huske konteksten. Vokser med længden af teksten |
| **MLX** | Apples egen motor til at køre modeller på Mac. Bruges af LM Studio |
| **Proprietær** | Lukket kildekode. Programmet må bruges, men koden er ikke offentlig |
| **Benchmark** | En fast test, som mange modeller måles på, så de kan sammenlignes |
| **Leaderboard** | En rangliste over modeller, målt på de samme benchmarks. Se afsnit 15 |

## 21. Kilder

Tjekket 5. november 2026.

- Ollama: installation og systemkrav for Windows, [docs.ollama.com/windows](https://docs.ollama.com/windows)
- Ollama: priser og privatliv for skymodeller, [ollama.com/pricing](https://ollama.com/pricing) og [ollama.com/blog/cloud-models](https://ollama.com/blog/cloud-models)
- Google: Gemma 4 med Ollama og hukommelseskrav, [ai.google.dev/gemma/docs](https://ai.google.dev/gemma/docs)
- OpenAI: gpt-oss-20b og gpt-oss-120b, Apache 2.0, kører på 16 GB (gpt-oss-20b) og 80 GB (gpt-oss-120b). Omtalt af bl.a. Tom's Hardware, august 2025
- Alibaba: Qwen 3.5 Small (0.8B, 2B, 4B, 9B) under Apache 2.0, marts 2026. Omtalt af VentureBeat
- Mistral: Ministral 3 (december 2025) og Mistral Small 4 (16. marts 2026), Apache 2.0
- Meta: Llama 4 Community License og begrænsningen for multimodale modeller i EU. Omtalt af The Decoder, april 2025
- Danish Foundation Models: Munin 1.0 og appen DFM Mimir, danish-foundation-models på Hugging Face
- Folketinget: Digitaliseringsministerens svar om DeepSeek, Statens IT og lokal kørsel (DIU alm. del, spm. 71, 2024-25)
- NIST/CAISI: "CAISI Evaluation of DeepSeek AI Models Finds Shortcomings and Risks", 30. september 2025
- SentinelOne og Censys: ca. 175.000 Ollama-servere åbne mod internettet, januar 2026. Omtalt af TechRadar og SC Media
- EU's AI-forordning, artikel 53 om udbydere af AI-modeller til almen brug og undtagelsen for open source
- EuroEval: benchmark for sprogmodeller på dansk og andre europæiske sprog, [euroeval.com](https://euroeval.com)
- LM Studio: gratis til brug på arbejdet fra 8. juli 2025 ([lmstudio.ai/blog/free-for-work](https://lmstudio.ai/blog/free-for-work)), systemkrav og funktioner i [lmstudio.ai/docs](https://lmstudio.ai/docs). Proprietær ifølge LM Studios App Terms of Service
- Danish Foundation Models: modelkort for munin-qwen3.5-9B og munin-gemma4-e4b på Hugging Face, og artiklen "DFM Mimir v1" (arXiv 2608.13517, august 2026)
- Google: hukommelseskrav for Gemma 4 i BF16, 8-bit og 4-bit, [ai.google.dev/gemma/docs/core](https://ai.google.dev/gemma/docs/core)

Leaderboards (afsnit 15), tjekket 10. november 2026:

- Artificial Analysis: åbne modeller opdelt efter størrelse (Tiny, Small, Medium, Large), [artificialanalysis.ai/models/open-source/small](https://artificialanalysis.ai/models/open-source/small). Intelligence Index version 5 fra oktober 2026, omtalt af Trending Topics og Implicator
- Arena (tidligere LMArena og Chatbot Arena), omdøbt 28. januar 2026, [arena.ai](https://arena.ai)
- EuroEval: ranglister for dansk og andre europæiske sprog, [euroeval.com](https://euroeval.com)
- MTEB: rangliste for embedding-modeller, [huggingface.co/spaces/mteb/leaderboard](https://huggingface.co/spaces/mteb/leaderboard)
- Hugging Face: hardwareindstillinger og panelet "Hardware compatibility" på modelsider med GGUF- og MLX-filer, [huggingface.co/docs/hub/hardware](https://huggingface.co/docs/hub/hardware)
- Hugging Face Open LLM Leaderboard: stoppet i marts 2025 ifølge holdet bag. Findes kun som arkiv
