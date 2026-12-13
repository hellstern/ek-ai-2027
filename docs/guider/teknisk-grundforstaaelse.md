# Teknisk grundforståelse

**Guide til kurset Anvendelse af kunstig intelligens · EK · Tue Hellstern**  
Hvad skal du selv kunne, og hvad skal du kunne tale med IT om?

!!! note "Om guiden"
    Guiden er oprindeligt lavet til et 8-ugers AI-forløb og er tilpasset dette kursus. Eksemplerne bruger fiktive virksomheder, bl.a. Ravnsø Boligservice A/S, som også er kursets gennemgående case.

Du skal ikke være udvikler for at bruge AI til at løse opgaver på din arbejdsplads. Men du skal vide nok til at bygge en prototype, forklare en løsning for din leder og stille de spørgsmål, der gør IT tryg. Guiden deler det op i tre lag. Begreberne er forklaret i [ordlisten](https://hellstern.github.io/laer-ordliste/).

| Lag | Hvad det betyder | Hvor på kurset |
|---|---|---|
| **1. Det skal du selv kunne** | Du gør det selv på din arbejdsplads, uden hjælp | Gang 1-6 |
| **2. Det skal du forstå og kunne forklare** | Du kan forklare det for kolleger og ledelse og vurdere, om en leverandør har ret | Gang 3-8 |
| **3. Det skal du kunne spørge IT om** | Du ved, hvad der skal afklares, og hvem der skal svare | Gang 6-8 |

## Lag 1: Det skal du selv kunne

| Færdighed | Hvad det dækker | Hvor I lærte det |
|---|---|---|
| **Prompting** | Skrive en prompt med rolle, opgave, kontekst, eksempler, format og grænser. Rette den, når testen viser fejl | Gang 1 |
| **Claude-projekter** | Oprette et projekt med instruktion og vidensfiler, så en hel afdeling kan bruge det samme | Gang 1 og 4 |
| **Skills** | Pakke en arbejdsgang, så den bliver gjort ens hver gang. Se [Lær skills](https://hellstern.github.io/laer-skills/) | Gang 5 |
| **Agenter i OpenCode** | Skrive en agentfil med mål, rettigheder og stopregler, og teste den. Se [Lær OpenCode](https://hellstern.github.io/laer-opencode/) | Gang 5 |
| **Vibe coding** | Bygge en klikbar prototype ud fra en beskrivelse, lade en kollega teste den kritisk og vise den frem | Gang 6 |
| **Test af output** | Lave et testsæt med forventet udfald, før du bygger, og score resultatet bagefter | Gang 1, 2, 6, 8 og 9 |
| **Regneark til business case** | Sætte minutter, antal og timepris op, skille kontant besparelse fra frigjort tid og vise tre scenarier | Gang 2 |

**Tommelfingerregel:** Hvis dine kolleger kan se det på skærmen inden for en dag, skal du kunne lave det selv.

## Lag 2: Det skal du forstå og kunne forklare

Du skal ikke bygge det her. Du skal kunne forklare det med dine egne ord og opdage, når en leverandør lover for meget.

| Begreb | Det skal du kunne sige til kolleger og ledelse |
|---|---|
| **Sprogmodel (LLM)** | Den gætter det mest sandsynlige næste ord ud fra det, den har lært. Den ved ikke, om noget er sandt. Derfor tester vi |
| **Tokens og kontekstvindue** | Modellen læser og skriver i bidder, der hedder tokens. Prisen og grænsen for, hvor meget den kan læse ad gangen, måles i tokens |
| **API** | Den dør, et program bruger til at tale med modellen eller med et andet system. Når en løsning skal køre uden et menneske ved tasterne, går det gennem et API |
| **Pris i drift** | En chatlicens koster pr. bruger. Et API koster pr. token. Mange kald kan blive dyrt, og prisen kan ændre sig |
| **RAG** | Modellen slår op i vores egne dokumenter, før den svarer. Svaret bliver aldrig bedre end dokumenterne |
| **MCP** | En fælles standard for at koble AI-værktøjer til systemer. Den bestemmer ikke, hvad AI'en må. Det skal stadig designes |
| **LLM-kald, workflow eller agent** | Ét trin, kendte trin eller trin, modellen selv vælger. Vælg det enkleste, der løser opgaven |
| **Hvor data ligger** | Hvilket land, hvilken leverandør, og bliver data brugt til træning? EU-hosting og databehandleraftale er de første spørgsmål |
| **Microsoft 365 og Copilot** | Copilot ser det, brugeren har adgang til. Er rettighederne i SharePoint rodede, finder Copilot også det, folk ikke burde se |
| **Open source og lokale modeller** | Modellen kan køre hos os selv eller hos en EU-leverandør, fx Mistral. Det giver kontrol, men kræver drift og ofte ringere kvalitet |
| **Prototype og produktion** | En prototype viser idéen. En løsning i produktion har login, backup, logning, sikkerhed og en, der retter fejl. Det er ofte 80 % af arbejdet |
| **EU AI Act, GDPR og NIS2** | Hvilken risikoklasse løsningen har, hvad der gælder for persondata, og om virksomheden er omfattet af NIS2. Din vurdering er indikativ. En jurist skal ind over, når det er alvor |

**Tommelfingerregel:** Hvis du ikke kan forklare det på to minutter uden fagord, så slå det op i ordlisten, før du forklarer det for din leder.

## Lag 3: Det skal du kunne spørge IT om

Har din arbejdsplads ingen IT-afdeling, er det typisk en ekstern IT-leverandør, der passer computere og Microsoft 365. Spørgsmålene er de samme. Stil dem tidligt, og skriv svarene ind i README'en i dit repository. Ubesvarede spørgsmål skriver du som antagelser.

### Systemer og data

1. Hvilke systemer skal løsningen læse fra, og hvilke må den skrive til?
2. Hvem ejer data, og hvem må give adgang til dem?
3. Indeholder data personoplysninger, og har vi en databehandleraftale med leverandøren?
4. Hvor skal løsningen køre: i Microsoft 365, hos en leverandør i skyen eller hos os selv?

### Sikkerhed og adgang

5. Hvad siger vores sikkerhedspolitik om AI-værktøjer? Er der værktøjer, der er godkendt eller forbudt?
6. Hvordan styres adgangen: med vores eget login (fx Microsoft Entra ID), eller skal brugerne have en ny konto?
7. Hvad bliver logget, og hvem kan se loggen?
8. Er vi omfattet af NIS2, og hvad betyder det for nye leverandører?

### Drift og ansvar

9. Hvem drifter løsningen, når den er i brug, og hvem retter fejl?
10. Hvad sker der, når modellen eller leverandørens pris ændrer sig?
11. Hvordan slår vi løsningen fra, hvis noget går galt?
12. Hvem skal godkende, før vi tager den i brug?

**Tommelfingerregel:** Lov aldrig kolleger eller ledelse en dato, før IT har svaret på spørgsmål 1, 5 og 9.

## Sådan bruger du det på din arbejdsplads

- **Idéen:** Brug lag 2 til at forklare din leder, hvad der er muligt, og hvad det koster i drift.
- **Afklaring:** Stil spørgsmålene fra lag 3 til IT, og skriv svarene ned. Ubesvarede spørgsmål bliver antagelser.
- **Prototype:** Byg den selv med lag 1. Sig tydeligt, at det er en prototype, og hvad der mangler, før den kan tages i brug.
- **Ejerskab:** Aftal med IT og din leder, hvem der ejer løsningen, når den er i brug.

## Kilder og videre læsning

- [Ordlisten til forløbet](https://hellstern.github.io/laer-ordliste/): alle begreber og forkortelser
- [Lær OpenCode](https://hellstern.github.io/laer-opencode/) og [Lær skills](https://hellstern.github.io/laer-skills/): lag 1
- [Guide til vibe coding](vibe-coding.md): prototyper i Lovable
- Anthropic: [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): LLM-kald, workflow og agent
- [Model Context Protocol](https://modelcontextprotocol.io): specifikationen for MCP
- [Gang 7](../gange/gang-7.md): AI-forordningen, risikoklasser og roller
