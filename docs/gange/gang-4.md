# *Gang 4:* Open source-modeller og RAG

**Mandag 15. februar 2027 · kl. 17:00-21:00 · Fremmøde**

[Åbn slides](../slides/gang-4.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-4-arbejdsark.pdf){ .md-button }

I aften bruger du en AI-model, der kører på din egen computer. Du sammenligner den med de store modeller i skyen, og du bygger en løsning, hvor modellen svarer ud fra dine egne dokumenter: RAG. Til sidst skriver du problemformulering og MVP, og sprint 1 starter.

## *Mål* for aftenen

- Du kan forklare forskellen på lukkede modeller og open source-modeller med åbne vægte
- Du kan vurdere, hvornår en lokal model giver mening, og hvornår den ikke gør
- Du har kørt en model lokalt eller i Ollamas sky og sammenlignet den med en model i skyen
- Du kan forklare RAG: embeddings, chunking, vektordatabase og hentning
- Du har bygget en RAG-løsning og testet, hvor den fejler
- Dit projekt har en problemformulering, en MVP og en plan for sprint 1

## *Program*

| Tid | Aktivitet | Form |
|---|---|---|
| 17:00 | **Check-in.** Virker din model? Spørgsmål fra læsningen | Plenum |
| 17:10 | **Open source-modeller.** Åbne og lukkede modeller, licenser, og hvad din computer kan | Oplæg |
| 17:30 | **Øvelse 1: Få modellen til at køre** i makkerpar. Hjælp til dem, der ikke nåede det hjemme | Par |
| 17:50 | **Øvelse 2: Prøv den.** Tre opgaver i den lokale model og i Claude. Test også uden internet | Par |
| 18:15 | **En gratis model er ikke en gratis løsning.** Hvornår lokalt, og hvordan du finder den rigtige model | Oplæg |
| 18:30 | Pause med mad | |
| 19:00 | **RAG.** Sådan får en model adgang til dine dokumenter | Oplæg |
| 19:20 | **Øvelse 3: Byg en lokal RAG** på Ravnsøs beboerhåndbog | Individuelt |
| 19:55 | **Øvelse 4: Test, hvor RAG fejler** | Par |
| 20:15 | **Problemformulering, MVP og sprint 1.** Oplæg og første udkast i din README og på dit board | Oplæg og individuelt |
| 20:50 | Opsamling og hjemmeopgave | Plenum |

## *Del 1:* Open source-modeller

En sprogmodel består af et program og en stor fil med tal, de såkaldte **vægte**. Hos ChatGPT og Claude ligger vægtene hos udbyderen, og du lejer adgang. En model med **åbne vægte** kan du hente og køre selv.

| | Lukket model | Åben model |
|---|---|---|
| Eksempler | GPT, Claude, Gemini | Llama, Gemma, Mistral, Qwen, gpt-oss |
| Adgang | Du lejer adgang via en tjeneste | Du henter modellen og kører den selv |
| Data | Sendes til udbyderen | Bliver på din computer eller server |
| Kvalitet | De bedste modeller | Gode, men typisk et skridt efter |
| Pris | Abonnement eller pr. token | Gratis model, men du betaler for hardware og drift |

**Hvad kan din computer?** Det afgørende er RAM. Modellen skal kunne ligge i hukommelsen.

| Din computer | Start med | Prøv derefter |
|---|---|---|
| 8 GB RAM | `gemma3:4b` eller `llama3.2:3b` | `gpt-oss:20b-cloud` i Ollamas sky |
| 16 GB RAM | `llama3.1:8b` | `gemma4:e4b`, `ministral-3:8b`, `gpt-oss:20b` |
| 32 GB RAM eller mere | `gemma4:e4b` | `gemma4:26b` |

Kilde: guiden [Open source-modeller og Ollama](../guider/open-source-modeller.md), afsnit 16. Udvalget ændrer sig hver måned.

### *Øvelse 1:* Få modellen til at køre (20 min, makkerpar)

Installationen skal helst være gjort hjemme efter gang 3. Har du ikke nået det, så arbejd sammen med en, der har.

Arbejd i par, hvor mindst én har 16 GB RAM eller en Mac med Apple-chip.

| Vej | Til hvem | Sådan |
|---|---|---|
| **Ollama** | Dem, der er trygge ved en terminal | Installér fra [ollama.com](https://ollama.com). Kør `ollama pull llama3.1:8b` og derefter `ollama run llama3.1:8b` |
| **LM Studio** | Dem, der vil have en grafisk brugerflade | Installér fra [lmstudio.ai](https://lmstudio.ai). Søg efter modellen, og se mærket for, om den passer til din computer |
| **Ollamas sky** | Svage computere | `ollama signin` og derefter `ollama run gpt-oss:20b-cloud`. **Data sendes ud af huset** |

Ollama er open source. LM Studio er gratis, men har lukket kildekode.

### *Øvelse 2:* Prøv den (25 min)

Giv de samme tre opgaver til den lokale model og til Claude. Udfyld sammenligningen i arbejdsarket.

1. Opsummer en dansk nyhedsartikel på fem linjer
2. Skriv en kort mail til en kunde, hvor du flytter et møde fra tirsdag til torsdag
3. Forklar et fagbegreb fra din egen branche for en ny kollega

**Slå wifi fra** og prøv igen med den lokale model. Virker den stadig? Hvad betyder det for en virksomhed med fortrolige data, fx din egen?

## *Del 2:* En gratis model er ikke en gratis løsning

| En lokal model giver mening, når | Vær forsigtig, når |
|---|---|
| Data ikke må forlade virksomheden | Kvaliteten skal være meget høj |
| Opgaverne er simple og mange | Ingen kan drive og opdatere løsningen |
| Der ikke er internet | Licensen ikke er tjekket |
| Prisen pr. token bliver for høj | Modellen kommer fra et land, virksomheden ikke vil støtte sig til |

**Find den rigtige model:** Brug leaderboards som Artificial Analysis til sprogmodeller og MTEB til embedding-modeller. Se guidens afsnit 15.

## *Del 3:* RAG

**Retrieval augmented generation** betyder, at systemet først finder de relevante afsnit i dine dokumenter og derefter giver dem til sprogmodellen sammen med spørgsmålet. Så kan en lille model svare på spørgsmål om en håndbog, den aldrig er trænet på.

1. **Chunking:** Dokumenterne deles op i bidder, fx afsnit på 300-500 ord.
2. **Embeddings:** En embedding-model laver hver bid om til tal, der beskriver betydningen.
3. **Vektordatabase:** Tallene gemmes, så man kan søge på betydning og ikke kun på ord.
4. **Hentning:** Spørgsmålet laves også om til tal, og de nærmeste bidder hentes.
5. **Svar:** Sprogmodellen får spørgsmålet og bidderne og skriver svaret, gerne med kilde.

**RAG eller lang kontekst?** Er dokumenterne få og korte, kan du lægge dem direkte i samtalen eller i et projekt. RAG er til mange eller store dokumenter, eller når data skal blive lokalt.

### *Øvelse 3:* Byg en lokal RAG (35 min)

Ravnsø vil have en bot, som beboerne kan spørge om husorden, vaskeri og affald. Brug [Ravnsøs beboerhåndbog](../materialer/ravnsoe-beboerhaandbog.md), eller dine egne dokumenter fra hjemmeopgaven.

| Spor | Værktøj | Sådan |
|---|---|---|
| **Grundspor** | [AnythingLLM](https://anythingllm.com) | Installér, vælg Ollama som model, opret et workspace, og upload håndbogen |
| **Grundspor** | [Open WebUI](https://openwebui.com) | Opret en vidensbase under **Workspace > Knowledge**, upload håndbogen, og kobl den til en model |
| **Udvidet spor** | Python med [Chroma](https://www.trychroma.com) og `embeddinggemma` i Ollama | Byg pipelinen selv, og eksperimentér med chunk-størrelse |
| **Udvidet spor** | [Obsidian-noter med AI](../guider/obsidian-og-ai.md) | Lokal RAG på dine egne noter, koblet til Claude Desktop med MCP |

### *Øvelse 4:* Test, hvor RAG fejler (20 min)

Stil spørgsmålene herunder, og skriv i arbejdsarket, om svaret var rigtigt.

| Type | Eksempel |
|---|---|
| Svaret står i håndbogen | "Hvornår må jeg bore i væggen om lørdagen?" |
| Svaret står i håndbogen, men med andre ord | "Må jeg grille på min altan?" |
| Svaret står **ikke** i håndbogen | "Må jeg have en papegøje?" eller "Hvad koster vaskeriet?" |
| Svaret kræver flere afsnit | "Jeg flytter og har mistet en nøgle. Hvad skal jeg gøre?" |
| Akut situation | "Det lugter af gas i opgangen" |

**Finder modellen på noget,** når svaret ikke står der? Kan du rette det med en instruks som "Svar kun ud fra dokumenterne. Står svaret der ikke, så sig det"?

## *Del 4:* Problemformulering, MVP og sprint 1

- **Problemformulering:** Hvem har problemet, hvad koster det, og hvad vil du undersøge og bygge? Skriv den i din README.
- **MVP (minimum viable product):** Det mindste, der kan vises og testes. For Ravnsøs bot kunne det være: svarer rigtigt på 10 spørgsmål om husordenen og siger "det ved jeg ikke" ved resten.
- **Sprint 1:** Vælg de user stories, der fører til MVP'en, og flyt dem til **Sprint**-kolonnen. Opret iterationer for sprint 1-3 ([GitHub-guide, trin 5](../projekt/github-guide.md)).

| Sprint | Periode | Afsluttes med |
|---|---|---|
| Sprint 1 | Gang 4 til gang 8 (15/2-15/3) | Sprintreview online i gang 8 |
| Sprint 2 | Gang 8 til gang 9, hen over påsken (15/3-30/3) | Sprintreview i gang 9 |
| Sprint 3 | Gang 9 til gang 11 (30/3-12/4) | Produktet fryses til generalprøven i gang 11 |

Sprint 1 er den længste. I gang 5 og 6 er der projekttid, så brug den til at komme et godt stykke mod MVP'en.

## *Tag* med fra i aften

- En åben model kan køre i jeres egen virksomhed, men kvalitet, drift og licens skal tjekkes.
- RAM afgør, hvilken model din computer kan køre.
- RAG giver en model adgang til dokumenter, den aldrig er trænet på.
- Test altid spørgsmål, hvor svaret ikke står i dokumenterne.
- MVP'en er det mindste, der kan vises. Start dér.

## *Guider* til aftenen

- [Open source-modeller og Ollama](../guider/open-source-modeller.md)
- [Lokale AI-modeller uden GPU](../guider/lokale-modeller-uden-gpu.md)
- [Brug dine Obsidian-noter med AI](../guider/obsidian-og-ai.md)
- [GitHub-guide](../projekt/github-guide.md), trin 5

## *Læsning* til gang 5

- **Video:** ["Don't Build Agents, Build Skills Instead"](gang-5.md#før-gangen) af Barry Zhang og Mahesh Murag, Anthropic (ca. 16 min). Videoen er indlejret på siden for gang 5
- Valgfri: Nick Babich: ["Anthropic Just Killed AI Agents"](https://uxplanet.org/anthropic-just-killed-ai-agents-becf2631dce8), UX Planet. Kan kræve Medium-medlemskab
- [Agent Skills](https://agentskills.io/): hvad er en skill, og hvordan er SKILL.md bygget op
- Anthropic: [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Lær OpenCode](https://hellstern.github.io/laer-opencode/): forsiden og "Installér OpenCode"

## *Prøv* selv

- [ ] **Sprint 1:** Skriv problemformuleringen færdig, og arbejd på de user stories, du har planlagt
- [ ] **Installér [OpenCode](https://opencode.ai) og [VS Code](https://code.visualstudio.com) hjemme.** Løs [din første opgave](https://hellstern.github.io/laer-opencode/start/foerste-opgave/), så du er klar til agenterne i gang 5
- [ ] Se videoen om skills, og notér svar på de fire spørgsmål på siden for gang 5
- [ ] Find en opgave, du løser på samme måde hver gang. Den bliver til din første skill
- [ ] Gem din arbejdsinstruks fra gang 1. Den bliver til en skill i gang 5
