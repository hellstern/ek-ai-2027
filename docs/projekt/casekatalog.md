# Casekatalog: Projektforslag til eksamensprojektet

**Kursus:** Anvendelse af kunstig intelligens (Vf26)
**Bruges:** Gang 1 og 2, som sikkerhedsnet for studerende, der ikke selv finder et problem
**Eksamensform:** A.7 Mundtlig prøve kombineret med et praktisk produkt og en disposition

## Sådan bruges kataloget

Det bedste projekt tager udgangspunkt i et problem fra din egen arbejdsplads. Kan du ikke finde et, så vælg en case herfra og tilpas den til en virksomhed, du kender, eller til en fiktiv virksomhed.

Regler for brug af en case:

- Du skal tilpasse casen til en konkret (gerne fiktiv) virksomhed med navn, branche og brugere.
- Du skal bruge fiktive eller anonymiserede data. Brug aldrig rigtige persondata i projektet.
- Flere studerende må gerne vælge samme case, men produkterne skal være forskellige.
- Casen skal godkendes af underviseren i gang 2, ligesom egne problemer.

## Oversigt

| Nr. | Case | Primær AI-teknik | Sværhed | Gang med mest fokus |
|---|---|---|---|---|
| 1 | FAQ-bot på personalehåndbogen | RAG | Let | 3 |
| 2 | Sortering af kundehenvendelser | LLM-klassifikation og automatisering | Let til middel | 1, 2, 4 |
| 3 | Fakturadata til regneark | RPA og AI-udtræk | Middel | 2 |
| 4 | Mødereferat og opgaveliste | Prompting og SKILL-fil | Let | 1, 4 |
| 5 | Tilbudsskriver | Agent og SKILL-fil | Middel | 4 |
| 6 | Forudsigelse af kundeafgang | Machine Learning | Middel | 2 |
| 7 | Kvalitetskontrol med billedgenkendelse | Machine Learning (billeder) | Let | 2 |
| 8 | Lille intern app med AI-funktion | Vibe coding | Middel | 5 |
| 9 | Ordreassistent med adgang til data | MCP | Middel til svær | 5 |
| 10 | AI-screening af virksomhedens AI-brug | Prompting, vibe coding og AI Act | Middel | 6 |

---

## Case 1: FAQ-bot på personalehåndbogen

- **Problem:** Medarbejdere spørger HR om de samme ting igen og igen (ferie, sygdom, kørsel, udlæg), selvom svarene står i personalehåndbogen.
- **Typisk bruger:** HR, kontorchef, nye medarbejdere.
- **AI-teknik:** RAG (retrieval augmented generation) på interne dokumenter.
- **Grundspor:** Open WebUI med en lokal model i Ollama og en vidensbase med håndbogen.
- **Udvidet spor:** Egen RAG-pipeline i Python med selvvalgt chunking og vektordatabase.
- **MVP:** En chatbot, der svarer korrekt på 10 typiske spørgsmål og henviser til afsnittet i håndbogen.
- **Data:** En fiktiv personalehåndbog på 10-20 sider (kan genereres med en LLM).
- **Faldgruber:** Botten finder på svar, når håndbogen ikke dækker spørgsmålet. Test derfor også spørgsmål, der ikke kan besvares.
- **Kobling til kurset:** Gang 3 (open source og RAG), gang 6 (datasikkerhed ved lokal drift).

## Case 2: Sortering af kundehenvendelser

- **Problem:** En fælles indbakke modtager mange forskellige henvendelser, som manuelt skal læses og sendes videre til rette afdeling.
- **Typisk bruger:** Kundeservice, sekretariat, mindre webshop.
- **AI-teknik:** Klassifikation med en LLM og automatisering af flowet.
- **Grundspor:** n8n eller Node-RED, der henter mails, lader en LLM kategorisere dem og lægger dem i en mappe eller et regneark.
- **Udvidet spor:** Samme flow med en agent, der også skriver et svarforslag og vurderer, hvor sikker den er.
- **MVP:** 20 testmails bliver sorteret i 4-5 kategorier, og træfsikkerheden måles.
- **Data:** 20-50 fiktive kundemails.
- **Faldgruber:** Uklare kategorier giver dårlig træfsikkerhed. Definer kategorierne skarpt, før der bygges.
- **Kobling til kurset:** Gang 1 (prompting), gang 2 (automatisering), gang 4 (agenter).

## Case 3: Fakturadata til regneark

- **Problem:** Leverandørfakturaer kommer som PDF, og beløb, dato og leverandør tastes manuelt ind i et regneark eller et økonomisystem.
- **Typisk bruger:** Bogholderi, mindre virksomheder.
- **AI-teknik:** RPA kombineret med AI-udtræk af data fra dokumenter.
- **Grundspor:** Power Automate Desktop (Windows) eller n8n, der henter PDF'er fra en mappe, sender teksten til en LLM og skriver resultatet i et regneark.
- **Udvidet spor:** RPA Framework med Robot Framework og en lokal model.
- **MVP:** 10 fakturaer i forskellige layouts bliver aflæst, og fejlene registreres.
- **Data:** 10-20 fiktive fakturaer i forskellige formater.
- **Faldgruber:** Fejl i beløb er dyre. Løsningen skal vise, hvordan et menneske kontrollerer resultatet.
- **Kobling til kurset:** Gang 2 (RPA), gang 6 (ansvar og kontrol).

## Case 4: Mødereferat og opgaveliste

- **Problem:** Referater fra møder bliver skrevet sent eller slet ikke, og opgaver bliver glemt.
- **Typisk bruger:** Projektledere, teams, foreninger.
- **AI-teknik:** Prompting og en SKILL-fil, der sikrer en fast struktur.
- **Grundspor:** En SKILL.md, der omsætter en transskription til referat, beslutninger og opgaveliste med ansvarlig og frist.
- **Udvidet spor:** Lokal transskription (fx Whisper) og automatisk oprettelse af opgaver i et Kanban-board.
- **MVP:** Tre forskellige transskriptioner giver referater i samme struktur.
- **Data:** Fiktive mødetransskriptioner (kan optages i gruppen).
- **Faldgruber:** Optagelse af møder kræver samtykke. Det skal adresseres i løsningen.
- **Kobling til kurset:** Gang 1 (prompting), gang 4 (SKILL-filer), gang 6 (GDPR).

## Case 5: Tilbudsskriver

- **Problem:** Det tager lang tid at skrive tilbud, fordi priser, standardtekster og kundeoplysninger skal samles fra flere steder.
- **Typisk bruger:** Håndværksvirksomhed, konsulenthus, mindre IT-firma.
- **AI-teknik:** Agent med en SKILL-fil, prisliste og skabelon.
- **Grundspor:** En SKILL.md med virksomhedens tone, prisliste og tilbudsskabelon, som bruges i Claude eller OpenCode.
- **Udvidet spor:** En agent, der selv slår priser op, beregner totaler med et script og gemmer tilbuddet som fil.
- **MVP:** Tre kundeforespørgsler bliver til tre korrekte tilbud med rigtige priser.
- **Data:** Fiktiv prisliste, skabelon og kundeforespørgsler.
- **Faldgruber:** LLM'er regner forkert. Beregninger bør laves af et script og ikke af modellen.
- **Kobling til kurset:** Gang 4 (agenter og SKILL-filer).

## Case 6: Forudsigelse af kundeafgang

- **Problem:** Virksomheden opdager først, at en kunde er utilfreds, når kunden har opsagt sit abonnement.
- **Typisk bruger:** Abonnementsvirksomhed, fitnesscenter, SaaS-firma.
- **AI-teknik:** Machine Learning (klassifikation på historiske data).
- **Grundspor:** Orange Data Mining (no-code) med et færdigt datasæt.
- **Udvidet spor:** scikit-learn i et Jupyter- eller Colab-notebook.
- **MVP:** En model, der forudsiger afgang med en målt træfsikkerhed, og en forklaring af hvilke faktorer der vejer tungest.
- **Data:** Offentligt tilgængeligt churn-datasæt eller et genereret datasæt.
- **Faldgruber:** Høj træfsikkerhed kan skyldes skæve data. Den studerende skal kunne forklare evalueringen.
- **Kobling til kurset:** Gang 2 (Machine Learning).

## Case 7: Kvalitetskontrol med billedgenkendelse

- **Problem:** Produkter kontrolleres visuelt af en medarbejder, som skal skelne mellem godkendte og fejlbehæftede emner.
- **Typisk bruger:** Produktion, lager, fødevarer.
- **AI-teknik:** Billedklassifikation.
- **Grundspor:** Teachable Machine med egne billeder taget på mobilen.
- **Udvidet spor:** Eksport af modellen og brug i en lille webapp eller et script.
- **MVP:** En model, der skelner mellem "OK" og "fejl" på nye billeder, med en målt træfsikkerhed.
- **Data:** 50-100 egne billeder af en genstand (fx skruer, kiks, æbler).
- **Faldgruber:** Modellen lærer baggrunden i stedet for genstanden, hvis billederne er taget forskellige steder.
- **Kobling til kurset:** Gang 2 (Machine Learning), gang 5 (vibe coding, udvidet spor).

## Case 8: Lille intern app med AI-funktion

- **Problem:** En afdeling bruger regneark og mails til en proces, der kunne løses med en lille app, fx registrering af udstyr, booking af lokaler eller ferieplanlægning.
- **Typisk bruger:** Enhver afdeling med en "regneark-proces".
- **AI-teknik:** Vibe coding med en AI-funktion bygget ind, fx opsummering eller forslag.
- **Grundspor:** OpenCode eller et browserbaseret vibe coding-værktøj, der bygger en simpel webapp.
- **Udvidet spor:** App med database, test og en lokal model til AI-funktionen.
- **MVP:** En fungerende app med 3 user stories implementeret og testet.
- **Data:** Fiktive registreringer.
- **Faldgruber:** Koden virker, men ingen forstår den. Den studerende skal kunne forklare arkitekturen og vise test.
- **Kobling til kurset:** Gang 5 (vibe coding), agil tilgang gennem hele forløbet.

## Case 9: Ordreassistent med adgang til data

- **Problem:** Kundeservice skal slå ordrestatus op i flere systemer for at svare på et simpelt spørgsmål.
- **Typisk bruger:** Webshop, grossist.
- **AI-teknik:** MCP, så en AI-assistent kan hente data fra en database.
- **Grundspor:** En færdig MCP-server til SQLite eller filsystem koblet til en database med fiktive ordrer.
- **Udvidet spor:** En egen MCP-server i Python med få, veldefinerede værktøjer (fx `find_ordre`, `ordrestatus`).
- **MVP:** Assistenten svarer korrekt på 10 spørgsmål om ordrer og nægter at ændre data.
- **Data:** Fiktiv ordredatabase.
- **Faldgruber:** Assistenten får for mange rettigheder. Giv den kun læseadgang, og test prompt injection.
- **Kobling til kurset:** Gang 5 (MCP), gang 6 (AI-sikkerhed).

## Case 10: AI-screening af virksomhedens AI-brug

- **Problem:** Ledelsen ved ikke, hvilke AI-værktøjer medarbejderne bruger, og om brugen overholder AI-forordningen og GDPR.
- **Typisk bruger:** Ledelse, IT-ansvarlig, compliance.
- **AI-teknik:** Prompting og vibe coding af et lille spørgeskema- og vurderingsværktøj.
- **Grundspor:** En SKILL.md, der stiller spørgsmål om et AI-værktøj og giver en første risikovurdering og et udkast til retningslinjer.
- **Udvidet spor:** En vibe-coded webapp, der indsamler svar fra medarbejdere og laver en samlet oversigt.
- **MVP:** Fem fiktive AI-anvendelser bliver vurderet og placeret i en risikoklasse med begrundelse.
- **Data:** Fiktive beskrivelser af AI-brug i en virksomhed.
- **Faldgruber:** Værktøjet må ikke fremstå som juridisk rådgivning. Det skal tydeligt være en første screening.
- **Kobling til kurset:** Gang 6 (AI Act, AI-parathed og AI-politik).

---

## Vær opmærksom på højrisikoområder

Nogle idéer lyder oplagte, men falder ind under AI-forordningens højrisikoområder, fx brug af AI i ansættelse og rekruttering, i uddannelse og bedømmelse af elever og studerende eller i adgang til væsentlige ydelser. Sådanne projekter kan godt bruges, men projektet skal så behandle kravene i forordningen som en central del af løsningen. Tal med underviseren, før du vælger et projekt på disse områder.
