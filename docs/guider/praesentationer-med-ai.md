# Guide: præsentationer med AI

**Guide til kurset Anvendelse af kunstig intelligens · EK · Tue Hellstern**

!!! note "Om guiden"
    Guiden er oprindeligt lavet til et 8-ugers AI-forløb og er tilpasset dette kursus. Eksemplerne bruger fiktive virksomheder, bl.a. Ravnsø Boligservice A/S, som også er kursets gennemgående case.


Du laver præsentationer med AI på to måder og ser en tredje. Guiden kan bruges i øvelserne og derhjemme, hvis du vil prøve igen.

## Præsentationer med AI

- **Claude laver en PowerPoint-fil** Du beskriver præsentationen i chatten, Claude laver en .pptx-fil.  <strong>Det kræver:</strong> Gratis Claude-konto med filoprettelse slået til.
- **Claude for PowerPoint** Claude arbejder direkte i PowerPoint og følger skabelonens design.  <strong>Det kræver:</strong> Betalt Claude (Pro, Max, Team eller Enterprise) og PowerPoint fra Microsoft 365. Vi viser det som demo.
- **Claude skriver Marp** Slides som ren tekst, som du ser og eksporterer i VS Code.  <strong>Det kræver:</strong> Gratis Visual Studio Code og udvidelsen Marp for VS Code.

## Klar til øvelserne

1. Log ind på **claude.ai**.
2. Gå til **Settings** og **Capabilities**, og slå **Code execution and file creation** til. Uden den kan Claude ikke lave filer til dig.
3. Hav dine stikord til præsentationen klar.

**Del kun det, du vil dele.** Læg ikke adresse, telefonnummer, CPR-nummer eller andres oplysninger ind. Filoprettelse bruger mere af gratiskontoens brugsgrænse end almindelig chat, så lav hellere én god brief end ti hurtige forsøg.

## Kopiér skabelonen, og udfyld felterne i kantede parenteser

```text
Hjælp mig med en præsentation.
Målgruppe: [hvem ser den?]
Formål: [hvad skal de vide eller gøre bagefter?]
Hovedbudskab: [én sætning]
Indhold: [dine stikord]
Omfang: [antal] slides, højst 5 punkter pr. slide
Tone: [fx professionel og konkret]
Brug kun oplysninger, jeg giver dig.
Skriv [mangler], hvor du mangler noget.
Start med en disposition, og vent på min godkendelse.
```

Hvorfor disposition først? Det er meget lettere at rette strukturen end at rette færdige slides.

## Claude laver en PowerPoint-fil

### Opgave: 3 slides om din faglighed, og hvor AI kan skabe værdi i den.

## Sådan gør du

1. Udfyld brief-skabelonen. Målgruppe kan fx være "en leder i den branche, jeg kommer fra". Brug gruppens eksempler som indhold.
2. Læs dispositionen. Ret den med en besked, fx "slå slide 2 og 3 sammen, og tilføj et eksempel fra min branche".
3. Skriv: **"Lav præsentationen som en PowerPoint-fil."**
4. Download filen, og åbn den i PowerPoint, i PowerPoint på nettet (office.com, gratis Microsoft-konto) eller i Google Slides.
5. Ret **én ting via chatten** ("gør slide 2 kortere") og **én ting selv** i PowerPoint.
6. Notér: Hvad var godt? Hvad var forkert eller opdigtet? Hvad skulle du selv rette?

**Virker det ikke?** Tjek, at filoprettelse er slået til. Kommer der kun tekst, så skriv "lav en .pptx-fil, jeg kan downloade".

## Claude for PowerPoint

Claude for PowerPoint er et tilføjelsesprogram, der åbner Claude som et panel inde i PowerPoint. Claude kan læse præsentationen, lave nye slides, rette eksisterende slides og lave diagrammer. Den bruger skabelonens slide master, layout, skrifttyper og farver, så resultatet ligner resten af præsentationen.

- Det kræver en betalt Claude-konto (Pro, Max, Team eller Enterprise) og PowerPoint fra Microsoft 365 på Windows, Mac eller nettet.
- Tilføjelsesprogrammet findes i Microsoft Marketplace som "Claude by Anthropic for PowerPoint" og er i beta.
- Det er især nyttigt hos kunder, der har en fast skabelon og et fast design.

## Samme indhold som Marp

### Opgave: Lav præsentationen fra øvelse 1 igen som Marp, og eksportér den til PDF.

## Installér (første gang)

1. Hent og installér **Visual Studio Code** fra code.visualstudio.com.
2. Åbn VS Code. Klik på ikonet for **Extensions** i venstre side, søg efter **Marp for VS Code**, og klik **Install**.

## Lav præsentationen

1. Skriv til Claude i samme samtale som øvelse 1: **"Lav præsentationen som Marp Markdown. Brug theme: default og paginate: true."**
2. Opret en ny fil i VS Code, og gem den som `min-praesentation.md`. Filen skal ende på `.md`.
3. Kopiér Claudes tekst ind i filen, og gem.
4. Åbn preview: klik på ikonet **Open Preview to the Side** øverst til højre, eller tryk Ctrl+K og derefter V (Mac: Cmd+K og derefter V). Du ser nu dine slides.
5. Ret direkte i teksten, eller bed Claude om ændringer og kopiér igen.

## Eksportér

1. Klik på **Marp-ikonet** øverst til højre i editoren, og vælg **Export Slide Deck**.
2. Vælg **PDF**, og gem.

Eksport kræver, at Chrome, Edge eller Firefox er installeret. Marp kan også eksportere til PowerPoint, men som standard bliver slides til billeder, som ikke kan redigeres i PowerPoint. Brug PDF til fremlæggelser.

## Marp på én side

```markdown
---
marp: true
theme: default
paginate: true
---

# Titel på præsentationen

Undertitel eller dit navn

---

## Overskrift på slide 2

- Første punkt
- Andet punkt

---

<!-- _class: invert -->

## En slide med mørk baggrund
```

- `---` på sin egen linje adskiller slides.
- `#` er stor overskrift, `##` er mindre overskrift, `-` er punkter.
- Temaer: `default`, `gaia` eller `uncover`. Skift i linjen `theme:` øverst.
- `` giver én slide mørk baggrund i temaet default.
- **fed** skrives `**fed**`.

## Dit eksamensoplæg på 5 slides

### Vælg selv, om du laver det som PowerPoint-fil eller Marp. Oplægget skal kunne holdes på 7-8 minutter inkl. demo.

## De 5 slides

| Slide | Indhold |
|---|---|
| 1. Problemet | Hvem har problemet, og hvad koster det i dag? |
| 2. Løsningen | Hvilken AI-teknik og hvilke værktøjer, og hvorfor |
| 3. Demo | Vis produktet live. Hav skærmbilleder klar som backup |
| 4. Proces og test | Sprints, user stories og hvordan du har testet |
| 5. Risici og næste skridt | AI-forordningen, sikkerhed og hvad der mangler før drift |

## Brief og prøveoplæg

Forslag til brief: "Målgruppe: eksaminator og censor. Formål: at vise, at jeg kan omsætte AI-teori til en løsning på et konkret problem. Hovedbudskab: [én sætning om dit produkt]. Indhold: [stikord fra din disposition]. Omfang: 5 slides, højst 4 punkter pr. slide."

**Prøveoplæg:** Hold oplægget for to medstuderende. Få én ros og ét konkret forslag. Gem præsentationen i dit repository. Du bruger den ved prøveeksamen i gang 7.

## Tjek din præsentation, før du viser den

- [ ] Alle tal og navne kommer fra dig eller fra en kilde, du har tjekket
- [ ] Hver slide har ét tydeligt budskab
- [ ] Der er ikke mere tekst, end du kan sige på en minut pr. slide
- [ ] Der står intet `[mangler]` tilbage
- [ ] Der er ingen personoplysninger, du ikke vil dele
- [ ] Du kan stå inde for hver eneste linje

## Hjælp

### Ræk hånden op, eller spørg underviseren

Kan du ikke installere VS Code på din computer, så arbejd sammen med sidemanden, og prøv igen derhjemme med denne guide.
