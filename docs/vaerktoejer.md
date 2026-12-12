# Værktøjsoversigt

**Kursus:** Anvendelse af kunstig intelligens (Vf26)  
**Bruges:** Gennem hele forløbet og som støtte til læringsmålet om "værktøjs-landskabet samt kriterier for udvælgelse af værktøjer til specifikke opgaver"

Oversigten er et øjebliksbillede. Licenser, priser og funktioner ændrer sig hurtigt, så tjek altid værktøjets egen side, før det tages i brug i en virksomhed.

**Spor:** G = grundspor (no-code eller færdige skabeloner), U = udvidet spor (kode og egne opsætninger).

---

## Kriterier for valg af værktøj

Brug kriterierne, når du skal vælge og begrunde værktøjer i dit projekt og i din disposition.

| Kriterium | Spørgsmål |
|---|---|
| Opgave | Løser værktøjet netop den type opgave, problemet kræver? |
| Data og GDPR | Hvilke data sendes til værktøjet, og må de det? |
| Hosting | Kører det lokalt, i EU eller uden for EU? |
| Licens og pris | Er det open source, gratis med begrænsninger eller betalt? |
| Afhængighed | Hvor svært er det at skifte værktøj senere (lock-in)? |
| Modenhed | Bliver værktøjet vedligeholdt, og er der dokumentation? |
| Kompetencer | Kan brugerne og organisationen selv bruge og vedligeholde det? |
| Platform | Virker det på de styresystemer, brugerne har (Windows, Mac, Linux, ARM)? |

---

## 1. AI-assistenter (LLM'er i browseren)

| Værktøj | Udbyder | Licens og pris | Bemærkning | Gang | Spor |
|---|---|---|---|---|---|
| [ChatGPT](https://chatgpt.com) | OpenAI (USA) | Gratis version og betalt | Bredt udvalg af funktioner | 1 | G |
| [Claude](https://claude.ai) | Anthropic (USA) | Gratis version og betalt | Understøtter SKILL-filer og MCP | 1, 5, 6 | G |
| [Le Chat](https://chat.mistral.ai) | Mistral AI (Frankrig) | Gratis version og betalt | Europæisk udbyder | 1 | G |
| [Microsoft Copilot](https://copilot.microsoft.com) | Microsoft (USA) | Inkluderet i nogle Microsoft 365-licenser | Integreret i Office-pakken | 1 | G |

## 2. Open source-modeller

Modeller med åbne vægte, som kan køres lokalt. Licenserne varierer, så tjek dem før kommerciel brug.

| Model | Udgiver | Bemærkning | Gang |
|---|---|---|---|
| [Mistral (open weights-varianter)](https://huggingface.co/mistralai) | Mistral AI (Frankrig) | Europæisk alternativ | 4 |
| [Llama](https://huggingface.co/meta-llama) | Meta | Udbredt, egen licens | 4 |
| [Gemma](https://ai.google.dev/gemma) | Google | Små modeller, der kører på almindelige computere | 4 |
| [Qwen](https://huggingface.co/Qwen) | Alibaba | Stærke små modeller, også til kode | 4 |
| [gpt-oss](https://huggingface.co/openai) | OpenAI | Open weights fra OpenAI | 4 |

Modellerne findes på [**Hugging Face**](https://huggingface.co), som er det centrale katalog for open source-modeller og datasæt.

## 3. Lokal drift af modeller

| Værktøj | Hvad det er | Licens og pris | Platform | Gang | Spor |
|---|---|---|---|---|---|
| [Ollama](https://ollama.com) | Kører modeller lokalt fra kommandolinjen og via API | Open source, gratis | Windows, Mac, Linux | 4, 6 | G |
| [Open WebUI](https://openwebui.com) | Chat-brugerflade til Ollama med vidensbaser (RAG) | Åben kildekode, gratis | Browser (kræver opsætning) | 4 | G |
| [AnythingLLM](https://anythingllm.com) | Skrivebordsprogram til lokal chat og RAG | Open source, gratis | Windows, Mac, Linux | 4 | G |
| [LM Studio](https://lmstudio.ai) | Skrivebordsprogram til at hente og køre modeller | Gratis, ikke open source | Windows, Mac, Linux | 4 | G |

## 4. Machine Learning

| Værktøj | Hvad det er | Licens og pris | Platform | Gang | Spor |
|---|---|---|---|---|---|
| [Teachable Machine](https://teachablemachine.withgoogle.com) | Træn billed-, lyd- og positurmodeller i browseren | Gratis | Browser | 2 | G |
| [Orange Data Mining](https://orangedatamining.com) | Visuel ML med træk og slip | Open source, gratis | Windows, Mac, Linux | 2 | G |
| [scikit-learn](https://scikit-learn.org) | Python-bibliotek til klassisk ML | Open source, gratis | Python | 2 | U |
| [Jupyter](https://jupyter.org) / [Google Colab](https://colab.research.google.com) | Notebooks til Python | Gratis (Colab kræver Google-konto) | Lokalt / browser | 2 | U |

## 5. RPA og automatisering

| Værktøj | Hvad det er | Licens og pris | Platform | Gang | Spor |
|---|---|---|---|---|---|
| [Power Automate Desktop](https://learn.microsoft.com/power-automate/desktop-flows/introduction) | Klassisk RPA med optager og træk og slip | Gratis til personlige flows i Windows | Kun Windows, ikke ARM | 3 | G |
| [OpenRPA](https://github.com/open-rpa/openrpa) | Klassisk RPA med optager | Open source, gratis | Windows | 3 | G |
| [n8n](https://n8n.io) | Visuelle workflows med AI-trin og agenter | Fair-code (åben kildekode, begrænset licens) | Selvhostet eller cloud | 3, 5 | G |
| [Node-RED](https://nodered.org) | Visuelle flows til API'er og integrationer | Open source, gratis | Windows, Mac, Linux | 3 | G |
| [RPA Framework / Robot Framework](https://rpaframework.org) | RPA i kode med Python | Open source, gratis | Windows, Mac, Linux | 3 | U |
| [Skyvern](https://github.com/Skyvern-AI/skyvern) | AI-styret browserautomatisering | Open source | Selvhostet eller cloud | 3 (demo) | U |

## 6. RAG

| Værktøj | Hvad det er | Gang | Spor |
|---|---|---|---|
| [Open WebUI (vidensbaser)](https://docs.openwebui.com) | Upload dokumenter og chat med dem | 4 | G |
| [AnythingLLM](https://anythingllm.com) | Arbejdsområder med egne dokumenter | 4 | G |
| [Python med vektordatabase (fx Chroma)](https://www.trychroma.com) | Egen RAG-pipeline med selvvalgt chunking og embeddings | 4 | U |

## 7. Agenter og SKILL-filer

| Værktøj | Hvad det er | Licens og pris | Gang | Spor |
|---|---|---|---|---|
| [Agent Skills (agentskills.io)](https://agentskills.io) | Åben standard for SKILL.md-filer | Åben standard | 5 | G |
| [Claude](https://claude.ai) | Brug og oprettelse af skills | Gratis version og betalt | 5 | G |
| [OpenCode](https://opencode.ai) | Kodeagent i terminalen, virker med mange modeller inkl. Ollama | Open source, gratis | 5, 6 | G/U |
| [Claude Code](https://claude.com/claude-code) | Kodeagent fra Anthropic | Betalt | 5, 6 | U |
| [n8n (AI-agent)](https://n8n.io) | Agenter bygget visuelt i workflows | Fair-code | 5 | G |

## 8. Vibe coding

| Værktøj | Hvad det er | Licens og pris | Gang | Spor |
|---|---|---|---|---|
| [OpenCode](https://opencode.ai) | Kodeagent i terminalen | Open source, gratis (betaling for cloud-modeller) | 6 | G/U |
| [Lovable](https://lovable.dev) | Byg webapps i browseren ud fra en beskrivelse, uden installation | Gratis version og betalt | 6 | G |
| [Claude Code](https://claude.com/claude-code) | Kodeagent i terminal og IDE | Betalt | 6 | U |
| [GitHub Copilot](https://github.com/features/copilot) | AI-assistent i VS Code og andre editorer | Gratis version og betalt | 6 | U |
| [VS Code](https://code.visualstudio.com) | Editor til at se og rette koden | Gratis | 6 | G/U |

## 9. MCP

| Værktøj | Hvad det er | Gang | Spor |
|---|---|---|---|
| [modelcontextprotocol.io](https://modelcontextprotocol.io) | Specifikation, dokumentation og liste over servere | 6 | G |
| [Færdige MCP-servere (fx filsystem, SQLite)](https://github.com/modelcontextprotocol/servers) | Kobl en AI-assistent til filer eller en database | 6 | G |
| [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | Test og fejlfinding af MCP-servere | 6 | U |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | Byg egen MCP-server i Python | 6 | U |

## 10. Agilt projektarbejde

| Værktøj | Hvad det er | Licens og pris | Spor |
|---|---|---|---|
| [GitHub Projects](https://docs.github.com/issues/planning-and-tracking-with-projects) | Kanban-board koblet til kode | Gratis | G/U |
| [Trello](https://trello.com) | Simpelt Kanban-board | Gratis version | G |
| [Microsoft Planner](https://tasks.office.com) | Kanban i Microsoft 365 | Del af Microsoft 365 | G |
| [Taiga](https://taiga.io) | Agilt projektværktøj med Scrum og Kanban | Open source, gratis | G |

## 11. AI Act, AI-politik og sikkerhed

| Ressource | Hvad det er | Gang |
|---|---|---|
| [Digitaliseringsstyrelsens vejledninger (digst.dk)](https://digst.dk) | Vejledning om AI-færdigheder og forbudt AI-praksis | 7 |
| [Digitaliseringsstyrelsens guide om generativ AI](https://digst.dk/media/30850/110324-guide-til-virksomheder-om-generativ-kunstig-intelligens.pdf) | Guide til virksomheder om ansvarlig brug | 1, 7 |
| [EU AI Act Compliance Checker (artificialintelligenceact.eu)](https://artificialintelligenceact.eu) | Hurtig vurdering af om og hvordan forordningen gælder | 7 |
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org) | De vigtigste sikkerhedsrisici ved LLM-løsninger | 8 |

## 12. GitHub og versionsstyring

GitHub bruges gennem hele forløbet: Issues og Projects til den agile proces, repositories til SKILL-filer, prompts og kode, og som eksempel på at koble en LLM til et system. Se også [GitHub-guiden](projekt/github-guide.md).

| Værktøj | Hvad det er | Licens og pris | Platform | Gang | Spor |
|---|---|---|---|---|---|
| [GitHub (web)](https://github.com) | Repositories, Issues, Projects og Pages i browseren | Gratis version og betalt | Browser | 3-11 | G |
| [GitHub Desktop](https://desktop.github.com) | Synkronisering af lokale filer med GitHub uden kommandolinje | Gratis | Windows, Mac | 5, 6 | G |
| [GitHub Pages](https://pages.github.com) | Gratis hosting af simple websider og apps | Gratis for offentlige repositories | Browser | 6 | G |
| [GitHub MCP-server](https://github.com/github/github-mcp-server) | GitHubs officielle MCP-server, så en AI-assistent kan læse og oprette issues og filer | Open source, gratis | Claude, OpenCode m.fl. | 6 | G/U |
| [GitHub-forbindelse i Claude og ChatGPT](https://claude.ai) | Giv assistenten læseadgang til et repository | Del af assistentens abonnement | Browser | 5, 6 | G |
| [GitHub Copilot](https://github.com/features/copilot) | AI-assistent til kode og til issues | Gratis version og betalt | VS Code, GitHub | 6 | U |
| [Git (kommandolinje)](https://git-scm.com) | Versionsstyring i terminalen | Open source, gratis | Windows, Mac, Linux | 6 | U |
| [Codeberg](https://codeberg.org) / [Forgejo](https://forgejo.org) | Europæisk og open source-alternativ til GitHub | Gratis / open source | Browser / selvhostet | 7 (diskussion) | G |

---

## Installationsliste før kursusstart

Send listen ud sammen med spørgeskemaet om forudsætninger. Undervisningen er om aftenen, så installation sker hjemme og ikke i undervisningen.

| Før gang | Installér eller opret |
|---|---|
| 1 | Gratis konto på ChatGPT, Claude og Le Chat |
| 2 | GitHub-konto med to-faktor-godkendelse. Teachable Machine kører i browseren. Udvidet spor: Orange Data Mining |
| 3 | Power Automate Desktop (Windows) eller adgang til n8n eller Node-RED |
| 4 | Ollama eller LM Studio med mindst én lille model hentet, og Open WebUI eller AnythingLLM |
| 5 | OpenCode og VS Code. Løs den første opgave i Lær OpenCode |
| 6 | GitHub Desktop og en gratis konto på Lovable. Udvidet spor: Node.js eller Python til MCP-servere |
| 7 og 8 | Kamera, mikrofon og skærmdeling til de to online aftener |

GitHub Projects er standardværktøjet til Kanban på kurset. Trello, Planner eller Taiga kan bruges, hvis den studerendes arbejdsplads allerede bruger dem.

**Hardware:** Lokale modeller kræver typisk mindst 16 GB RAM for at køre små modeller rimeligt. Studerende med svagere computere kan bruge cloud-modeller.
