# Lokale AI-modeller uden GPU

**Guide til kurset Anvendelse af kunstig intelligens · EK · Tue Hellstern**  
Supplerende materiale · Kør AI på din egen computer

!!! note "Om guiden"
    Guiden er oprindeligt lavet til et 8-ugers AI-forløb og er tilpasset dette kursus. Eksemplerne bruger fiktive virksomheder, bl.a. Ravnsø Boligservice A/S, som også er kursets gennemgående case.

De fleste tror, at man skal have en dyr computer med et kraftigt grafikkort for at køre AI selv. Det er ikke rigtigt. En række små sprogmodeller kører fint på en almindelig bærbar med kun processoren (CPU) og nok hukommelse (RAM). De kan skrive, opsummere, forklare kode og løse enkle opgaver, uden at I betaler for API-kald, og uden at teksten forlader maskinen.

I skal ikke bruge lokale modeller i stedet for Claude. Men I skal kunne svare, når en kollega eller jeres leder spørger: "Kan vi ikke bare køre det selv?" Det her materiale giver jer et første, praktisk svar.

## Først: CPU, GPU og RAM

Før I går i gang, er det godt at kende de tre dele af computeren, der afgør, om en AI-model kan køre, og hvor hurtigt.

| Del | Hvad er det? | Rolle, når en AI-model kører |
|---|---|---|
| **CPU** (processor) | Computerens "hjerne". Har få, meget alsidige kerner, typisk 4-16 i en bærbar | Kan regne modellen igennem, men gør det i få spor ad gangen. Derfor går det langsommere |
| **GPU** (grafikkort) | Bygget til at tegne skærmbilleder. Har tusindvis af små kerner, der regner samtidig | Er ekstremt god til netop den slags regnestykker, en AI-model består af. Derfor bruges GPU'er til AI |
| **RAM** (arbejdshukommelse) | Computerens korttidshukommelse. Typisk 8-32 GB i en bærbar | Hele modellen skal ligge i hukommelsen, mens den kører. Er der ikke plads, kan modellen ikke starte |
| **VRAM** (grafikkortets hukommelse) | Separat, meget hurtig hukommelse, der sidder på et grafikkort | Kører modellen på GPU'en, skal den ligge i VRAM. Det er ofte VRAM, der sætter grænsen |

**Hvorfor taler alle om GPU'er?** En sprogmodel består af milliarder af tal (parametre). Hver gang modellen skriver ét ord, skal den regne med næsten alle tallene. Det er den samme simple regneoperation gentaget enormt mange gange, og det er præcis det, en GPU er bygget til. Derfor kører de store AI-tjenester i datacentre med enorme mængder GPU'er og lignende specialchips, og derfor er grafikkortproducenten NVIDIA blevet en af verdens mest værdifulde virksomheder.

**Hvorfor kan det så køre uden GPU?** Fordi modellerne i dette materiale er små. Et regnestykke viser det:

- En model har et antal parametre, fx 3 milliarder (skrives 3B).
- Hver parameter fylder et antal bits. I fuld præcision fylder den 16 bits (2 bytes). Lokale modeller bliver typisk komprimeret til ca. 4 bits (en halv byte). Det kaldes **kvantisering** og koster kun lidt i kvalitet.
- 3 milliarder parametre x en halv byte = ca. 1,5 GB. Med lidt ekstra til programmet giver det de ca. 2 GB, som `llama3.2:3b` fylder.

Sammenlign med de store modeller bag fx Claude. De er mange gange større og kræver derfor mange GPU'er med hver sin store VRAM. Det kan ingen bærbar.

**Hvad betyder GPU'en så for jer?** Den afgør hastigheden, ikke om det virker. Har computeren et understøttet grafikkort, bruger Ollama det automatisk. Ellers kører modellen på CPU'en. Det virker, men svaret kommer langsommere, ord for ord. Hastigheden afhænger især af, hvor hurtigt computeren kan flytte data mellem hukommelse og processor.

**Særligt om Mac:** Nyere Mac'er med Apple-chip (M1 og nyere) har *fælles hukommelse*, hvor CPU og GPU deler samme RAM. Derfor kører lokale modeller ofte godt på en Mac, selv uden separat grafikkort.

**Sådan tjekker I jeres egen computer:**

- **Windows:** Åbn Jobliste (Ctrl+Shift+Esc) og vælg fanen Ydeevne. Her står, hvor meget hukommelse I har, og om der er en GPU. Står der "Dedikeret GPU-hukommelse" med flere GB, har I et separat grafikkort. Står der kun "Delt GPU-hukommelse", er det et indbygget grafikkort, der låner af den almindelige RAM.
- **Mac:** Klik på Apple-menuen og vælg Om denne Mac. Her står chip og hukommelse.

## Hvorfor køre en model lokalt?

- **Data bliver hos jer.** Prompten og svaret behandles på jeres egen maskine. Det er relevant for virksomheder med fortrolige data, persondata eller krav om, at data ikke sendes til en cloudtjeneste uden for EU.
- **Ingen løbende pris pr. kald.** Modellen er gratis at hente. Prisen er jeres egen strøm og maskintid.
- **Virker offline.** Når modellen er hentet, kræver den ikke internet.
- **I lærer, hvordan modellerne virker.** I ser med egne øjne, hvad modelstørrelse betyder for kvalitet og hastighed.

Ulempen er tydelig: Små modeller er langt svagere end Claude og de andre store modeller. De laver flere fejl, opdigter oftere fakta, og de er markant dårligere på dansk end på engelsk. Brug dem til at eksperimentere, ikke til opgaver, hvor svaret skal være rigtigt.

## Kom i gang med Ollama

Ollama er et gratis program, der henter og kører modeller lokalt. Det findes til Windows, Mac og Linux.

1. **Installér Ollama.** Hent installationsprogrammet på ollama.com/download. På Windows kræver det Windows 10 (version 22H2) eller nyere, og det kræver ikke administratorrettigheder.
2. **Åbn en terminal.** På Windows: PowerShell. På Mac: Terminal.
3. **Kør en model.** Skriv fx `ollama run qwen3.5:0.8b`. Første gang hentes modellen, hvilket tager et par minutter. Derefter kan I skrive direkte til den i terminalen.
4. **Afslut** med `/bye`.

Nyttige kommandoer:

| Kommando | Hvad den gør |
|---|---|
| `ollama run <model>` | Henter modellen (første gang) og starter en samtale |
| `ollama list` | Viser de modeller, I har hentet |
| `ollama ps` | Viser hvilke modeller der kører, og hvor meget hukommelse de bruger |
| `ollama rm <model>` | Sletter en model og frigør diskplads |

Modellerne fylder fra knap 1 GB til omkring 7 GB hver. Slet dem, I ikke bruger.

## Ti modeller, der kører uden GPU

Størrelsen er download-størrelsen i Ollama. Modellen bruger mere RAM, når den kører, end den fylder på disken.

| # | Model (Ollama-navn) | Udvikler | Størrelse | Bedst til | Licens |
|---|---|---|---|---|---|
| 1 | `qwen3.5:0.8b` | Alibaba (Kina) | ca. 1 GB | Lette opgaver på ældre computere | Apache 2.0 |
| 2 | `gemma3:1b` | Google (USA) | ca. 0,8 GB | Enkle samtaler, omskrivning, korte resuméer | Gemma Terms of Use |
| 3 | `qwen3.5:2b` | Alibaba (Kina) | ca. 2,7 GB | God balance mellem størrelse og evne. Kan også læse billeder | Apache 2.0 |
| 4 | `llama3.2:3b` | Meta (USA) | ca. 2,0 GB | Generel assistent, fx en simpel offline-chatbot | Llama 3.2 Community License |
| 5 | `deepseek-r1:1.5b` | DeepSeek (Kina) | ca. 1,1 GB | Enkel matematik og logik. Viser sin tankegang | MIT |
| 6 | `qwen2.5-coder:3b` | Alibaba (Kina) | ca. 1,9 GB | Programmering: skrive, forklare og fejlsøge kode | Qwen Research (ikke kommerciel brug) |
| 7 | `phi4-mini` | Microsoft (USA) | ca. 2,5 GB | Matematik, logik og kode. Understøtter dansk | MIT |
| 8 | `granite4:3b` | IBM (USA) | ca. 2,1 GB | Struktureret output og tool calling, fx til agenter og automatisering | Apache 2.0 |
| 9 | `ministral-3:3b` | Mistral AI (Frankrig) | ca. 3,0 GB | Tekst og billeder, tool calling, JSON-output | Apache 2.0 |
| 10 | `gemma4:e2b` | Google (USA) | ca. 4,6-7,5 GB | Tekst, billeder og lyd. Kræver mest RAM på listen | Apache 2.0 |

## Hvilken model skal I vælge?

I skal ikke hente alle ti. Start med den, der passer til opgaven:

| Behov | Start med |
|---|---|
| Ældre computer eller lidt hukommelse | `qwen3.5:0.8b` eller `gemma3:1b` |
| Almindelige spørgsmål og tekst | `qwen3.5:2b` eller `llama3.2:3b` |
| Programmering | `qwen2.5-coder:3b` (kun til egne forsøg, se licens) |
| Matematik og logik | `phi4-mini` eller `deepseek-r1:1.5b` |
| Automatisering og agenter | `granite4:3b` |
| Billeder og lyd | `gemma4:e2b`, hvis computeren kan bære den |
| Europæisk udvikler | `ministral-3:3b` fra Mistral AI |

## Hvor meget RAM skal der til?

Som tommelfingerregel:

- **4 GB RAM:** Kun de mindste modeller (0,8-1,5 mia. parametre), og forvent begrænsninger.
- **8 GB RAM:** Et realistisk udgangspunkt for flere af de små modeller.
- **16 GB RAM:** Behageligt til modeller omkring 3-4 mia. parametre og til `gemma4:e2b`.

Det er retningslinjer, ikke garantier. Processorens hastighed, hvor meget modellen er komprimeret (kvantisering), og hvor lang tekst I giver den (kontekstlængde), påvirker også hastigheden. Luk andre tunge programmer, og brug `ollama ps` til at se, hvad modellen faktisk bruger.

## Det skal I vide om licenserne

"Gratis at hente" er ikke det samme som "fri til alt". Når I senere foreslår en model til brug på jeres arbejdsplads, er licensen det første, I tjekker.

- **Apache 2.0 og MIT** (Qwen3.5, Granite, Ministral, Gemma 4, Phi-4-mini, DeepSeek-R1) må bruges kommercielt og ændres.
- **Qwen2.5-Coder 3B** er udgivet under en forskningslicens, der ikke tillader kommerciel brug. Søstermodellerne `qwen2.5-coder:1.5b` og `qwen2.5-coder:7b` er under Apache 2.0.
- **Llama 3.2** og **Gemma 3** har producentens egne vilkår med regler for, hvad modellen må bruges til. Læs dem, før I bygger noget på dem.

## Øvelse: Test to modeller mod hinanden (30 min)

Arbejd to og to. I skal bruge mindst 8 GB RAM. Har ingen af jer det, så brug `qwen3.5:0.8b` og `gemma3:1b`.

1. Hent to modeller fra listen, fx `qwen3.5:2b` og `llama3.2:3b`.
2. Giv begge modeller de samme tre opgaver:
   - **Dansk tekst:** "Skriv en kort mail på dansk til en kunde, hvor du flytter et møde fra tirsdag til torsdag."
   - **Fakta:** "Hvad er AI-forordningen, og hvornår træder den i kraft?"
   - **Logik:** "En butik sælger 3 æbler for 10 kr. Hvad koster 12 æbler?"
3. Giv samme opgaver til Claude.
4. Udfyld skemaet:

| | Model 1: | Model 2: | Claude |
|---|---|---|---|
| Dansk tekst (1-5) | | | |
| Fakta: rigtigt, delvist eller forkert? | | | |
| Logik: rigtigt svar? | | | |
| Hastighed (sek. til svar) | | | |

5. **Diskutér:** Jeres arbejdsplads vil bruge AI til at opsummere interne dokumenter med persondata. Vil I foreslå en lokal model, Claude eller begge? Hvad skal ledelsen vide, før den beslutter sig?

## Brug AI klogt

En lokal model svarer lige så selvsikkert, når den tager fejl, som når den har ret. Jo mindre modellen er, jo oftere sker det. Tjek altid fakta, tal og kode, før I bruger svaret til noget.

---

**Kilder** (tjekket 17. oktober 2026, tal og navne kan ændre sig, når der kommer nye versioner):

- Arham Ali: "10 AI Models You Can Run for Free Without a GPU", Python in Plain English (Medium), oktober 2026
- Ollama: modelsiderne på ollama.com/library (størrelser, funktioner og licenser)
- Ollama: dokumentation om Windows-krav og understøttede GPU'er, docs.ollama.com
- Hugging Face: modelkort for Qwen2.5-Coder-3B, Phi-4-mini og Ministral 3 3B (licenser og sprog)
- Mittwald: modelside for Qwen3.5 0.8B (licens)
