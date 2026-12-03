# Nye artifacts i Claude

**Guide til kurset Anvendelse af kunstig intelligens · EK · Tue Hellstern**

!!! note "Om guiden"
    Guiden er oprindeligt lavet til et 8-ugers AI-forløb og er tilpasset dette kursus. Eksemplerne bruger fiktive virksomheder, bl.a. Ravnsø Boligservice A/S, som også er kursets gennemgående case.

*Tjekket 11. november 2026. Whiteboards og Sheets er i beta, så knapper og funktioner kan ændre sig. Tjek kilderne sidst i vejledningen, hvis noget ser anderledes ud hos dig.*

## Kort fortalt

Den 10. november 2026 fik Claude tre nye artifact-typer: **Whiteboards** (beta), **Sheets** (beta) og **Data**. De ligger ved siden af Docs, Slides og Design, som du måske allerede kender.

En artifact er noget, Claude laver til dig, og som lever videre efter samtalen: et dokument, en præsentation, et regneark eller en tavle. Den åbner ved siden af chatten, du kan rette direkte i den, og du kan dele den med andre.

For dig som deltager er Whiteboards det mest oplagte nye værktøj. Det passer godt til casearbejdet, hvor gruppen skal have overblik over et problem, før I skriver jeres løsning. Sheets er nyttigt, når casen kræver et budget, en tracker eller en beregning.

## Overblik over artifact-typerne

Der findes nu syv typer. De tre første virker på alle planer, også den gratis. Resten kræver en betalt plan.

| Type | Bruges til | Status | Planer |
| --- | --- | --- | --- |
| Docs | Dokumenter, I skriver sammen med Claude og hinanden | Frigivet | Alle, også Free |
| Slides | Præsentationer, fx ud fra en rapport eller fil | Frigivet | Alle, også Free |
| Design | Mockups, prototyper, one-pagers og landingssider | Frigivet | Alle, også Free |
| Whiteboards | Fælles tavle til idéudvikling, flows og tidslinjer | Beta, ny | Pro, Max, Ultra, Team, Enterprise |
| Sheets | Regneark med faner, formler og dropdown-lister | Beta, ny | Pro, Max, Ultra, Team, Enterprise |
| Data | Dashboards og datahistorier fra en datakilde | Frigivet, ny (tidligere Dashboards) | Pro, Max, Ultra, Team, Enterprise |
| Motion | Korte animerede forklaringsvideoer | Beta | Team, Enterprise |

På Team-planer er Whiteboards, Sheets og Data slået til fra start. På Enterprise skal en ejer først slå Whiteboards og Sheets til under Organization settings > Artifacts.

### Hvad kræver hvilken plan

Med en gratis konto kan du lave artifacts i en chat og bruge Docs, Slides og Design. Alt andet kræver en betalt plan.

| Funktion | Free | Pro | Max | Ultra | Team | Enterprise |
| --- | --- | --- | --- | --- | --- | --- |
| Lave artifacts i en chat | Ja | Ja | Ja | Ja | Ja | Ja |
| Starte fra Docs, Slides eller Design | Ja | Ja | Ja | Ja | Ja | Ja |
| Starte fra Data | Nej | Ja | Ja | Ja | Ja | Ja |
| Starte fra Whiteboards (beta) | Nej | Ja | Ja | Ja | Ja | Ja |
| Starte fra Sheets (beta) | Nej | Ja | Ja | Ja | Ja | Ja |
| Starte fra Motion (beta) | Nej | Nej | Nej | Nej | Ja | Ja |
| Forbinde dine apps til en artifact | Nej | Ja | Ja | Ja | Ja | Ja |
| Gemme data i en artifact | Nej | Ja | Ja | Ja | Ja | Ja |

## Sådan kommer du i gang

Du kan oprette en artifact på tre måder:

1. **Spørg i en chat.** Skriv fx "Lav et whiteboard til vores case om kundeservice".
2. **Vælg Output i beskedfeltet** og vælg en skabelon, før du sender din besked.
3. **Gå til fanen Artifacts** i sidepanelet og vælg en skabelon der.

Alt, du laver, bliver gemt under fanen Artifacts ([claude.ai/artifacts](https://claude.ai/artifacts)). Her finder du det igen, uanset hvilken chat det blev lavet i.

Virker det ikke, så tjek to ting:

- Indstillingen **Create and edit files** skal være slået til under Settings > Capabilities.
- Whiteboards, Sheets og Data kræver en betalt plan.

Du kan rette en artifact på to måder: bed Claude om ændringen, eller ret selv direkte i dokumentet, regnearket eller på tavlen. I et dokument kan du markere et stykke tekst og vælge **Edit with Claude**.

## Whiteboards i casearbejdet

Et whiteboard er en fælles tavle, hvor gruppen og Claude tænker sammen. I kan skrive, tegne eller diktere, og Claude ordner indholdet i grupper, flows, diagrammer og tidslinjer. Diktering virker på dansk og følger browserens sprog.

**Whiteboards kræver en betalt plan:** Pro, Max, Ultra, Team eller Enterprise. Med en gratis konto kan du ikke oprette et whiteboard.

### Forslag til arbejdsgang

1. **Opret tavlen.** Én i gruppen går til fanen Artifacts, vælger Whiteboard og beskriver casen i et par sætninger.
2. **Del den.** Klik på Share og inviter resten af gruppen. Alle arbejder på tavlen samtidig og kan flytte rundt på indholdet.
3. **Tøm hovederne.** Alle skriver deres noter ind: kundens problem, idéer, risici, spørgsmål. Sortér ikke endnu.
4. **Lad Claude ordne.** Bed Claude gruppere noterne efter tema eller lægge dem ind på en tidslinje.
5. **Find hullerne.** Spørg Claude, hvad der mangler mellem to trin. Forslagene lander på tavlen, og I vælger selv, hvad der bliver.
6. **Gå i dybden.** Træk en markering hen over en del af tavlen for kun at spørge Claude om den del.
7. **Lav afleveringen.** Bed Claude omdanne tavlen til et dokument eller en præsentation.

### Prompts, du kan kopiere

- "Start et whiteboard til vores case. Kunden er en mellemstor virksomhed, der vil bruge AI i kundeservice. Lav sektioner til problem, interessenter, løsningsidéer og risici."
- "Gruppér alle noter efter tema, og giv hver gruppe en overskrift."
- "Tegn kundens nuværende proces fra henvendelse til afsluttet sag som et flow."
- "Hvad mangler der mellem trin 3 og trin 4?"
- "Lav en oversigt over vores tre løsningsforslag med fordele og ulemper."
- "Lav tavlen om til en projektplan med ansvarlige og datoer."

### Hvad tavlen er god til

- Proceskortlægning: kundens arbejdsgang fra start til slut.
- Beslutninger: valgmuligheder stillet op med afvejninger.
- Planlægning: en løs plan gjort til tidslinje med ansvarlige og datoer.
- Retrospektiv: hvad gik godt og skidt i ugens case, grupperet af Claude med handlingspunkter pr. person.

Når I er færdige, kan tavlen eksporteres som billede under Share > Export > PNG. Med Send to kan den sendes videre til Lucid, Miro eller Zoho Vani.

## Sheets

Sheets laver et regneark ud fra en almindelig prompt, med faner, formler, formatering og dropdown-lister. Claude retter direkte i cellerne og markerer hver ændring, så du kan se, hvad der er sket.

Brug det i casearbejdet til fx:

- et budget eller en simpel business case for kundens AI-løsning
- en tracker over opgaver, ansvarlige og status
- en sammenligning af værktøjer eller leverandører på pris og funktioner

Prøv fx: "Lav et regneark med et budget for et AI-pilotprojekt på tre måneder. En fane til omkostninger, en til forventede besparelser og en oversigt, der regner tilbagebetalingstiden ud."

Sheets er til enkle regneark. Har du brug for alt det, Excel kan, så eksportér til .xlsx eller CSV og arbejd videre i Excel.

## Data

Data er det nye navn for Claude Dashboards, som kom i beta i oktober. Det laver dashboards, datahistorier og korte fortalte videoer oven på en datakilde, fx et datavarehus eller et CRM.

Det kræver en dataforbindelse, så det er mindre relevant i selve casearbejdet. Det er til gengæld værd at kende som konsulent, fordi det er det, mange kunder vil spørge efter. Tre ting at huske:

- **Certificerede måletal (beta):** kundens datateam kan godkende en forespørgsel, og grafer bygget på den får et mærke.
- **Live-deling (beta):** modtagere ser opdaterede tal uden selv at have adgang til datakilden.
- **Sporede ændringer:** man kan se, hvem der har ændret hvad, og rulle tilbage.

Data erstatter ikke et BI-værktøj. Til dybere analyse sender man dashboardet videre til et egentligt analyseværktøj.

## Deling og eksport

En artifact er privat, indtil du deler den. Du deler med knappen Share, og modtageren skal have en Claude-konto for at åbne den.

- På Free, Pro og Max kan du dele med alle, der har linket.
- På Team og Enterprise bliver links inden for organisationen, medmindre en ejer har åbnet for ekstern deling.
- Et whiteboard kan deles med personer uden for organisationen via e-mail, hvis en ejer har slået det til.
- Delingsindstillinger ændres på web eller i Claude Desktop, ikke i mobilappen.

| Type | Eksport |
| --- | --- |
| Docs | Word, PDF, Markdown, Google Docs |
| Slides | PowerPoint, PDF, Google Slides |
| Design | PDF, PowerPoint, HTML, .zip |
| Whiteboards | PNG, eller Send to Lucid, Miro og Zoho Vani |
| Sheets | .xlsx, CSV |
| Motion | MP4 |

## Vær opmærksom på

- **Beta betyder ændringer.** Whiteboards og Sheets er i beta, så knapper og funktioner kan flytte sig.
- **Tavlen kender kun tavlen.** Claude arbejder ud fra det, der står på whiteboardet, og bruger ikke dine forbundne apps. Skriv de oplysninger ind, Claude skal bruge.
- **Ingen import.** Du kan ikke hente et whiteboard ind fra en fil.
- **Forbrug tæller.** Arbejde på et whiteboard bruger af din plans forbrugsgrænse ligesom en almindelig chat.
- **Pas på følsomme oplysninger.** Alle med adgang kan se alt på en delt tavle eller i et delt regneark. Skriv ikke kundedata eller personoplysninger ind, som gruppen ikke må se.
- **Tjek tallene.** Claude kan regne forkert eller misforstå en formel. Gennemgå et regneark, før du afleverer det til en kunde.

## Kilder

- [Sheets, Whiteboards og Data: lanceringsartiklen](https://claude.com/resources/articles/sheets-whiteboards-data)
- [Claude Artifacts: oversigt](https://claude.com/features/artifacts)
- [What are artifacts and how do I use them?](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)
- [Get started with Claude Whiteboards](https://support.claude.com/en/articles/18324319-get-started-with-claude-whiteboards)
