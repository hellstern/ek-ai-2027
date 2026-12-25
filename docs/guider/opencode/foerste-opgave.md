# Din første opgave

Nu skal du give agenten en mappe at arbejde i og en lille opgave at løse. Du arbejder med casen [Lyngholt Tæpper](casen.md), hvor alt er opdigtet, så der er ingen rigtige data på spil.

**Problemet:** Teamets beslutninger står spredt i tre referater. Du skal have samlet dem ét sted.

## Før du starter: data og godkendelser

To ting skal du vide, før du giver agenten sin første opgave:

- **Alt, hvad agenten læser, sendes til modellen.** Med de gratis modeller kan dine data blive gemt og brugt til træning. Brug derfor kun opdigtede eller offentlige data på kurset. Læs mere på [Modeller og dine data](modeller-og-data.md).
- **Agenten kan ændre filer.** Case-mappen indeholder en lille indstillingsfil, `opencode.json`, der får agenten til at **spørge dig**, før den skriver i en fil, kører en kommando eller arbejder uden for mappen. Når den spørger, er det dig, der bestemmer.

## Trin 1: Hent case-mappen

1. Hent [case-lyngholt.zip](filer/case-lyngholt.zip), hvis du ikke allerede har gjort det.
2. Pak filen ud, f.eks. i din Dokumenter-mappe. På Windows: højreklik og vælg **Udpak alle**. På Mac: dobbeltklik.
3. Tjek, at mappen `case-lyngholt` indeholder:

```text
case-lyngholt/
  referat-teammoede-2026-10-07.txt
  referat-teammoede-2026-10-21.txt
  referat-teammoede-2026-11-04.txt
  handlingsliste.md
  note-fra-webbureau.txt
  opencode.json
  LAES-MIG.txt
```

I denne øvelse bruger du kun de tre referater. De andre filer kan du bruge, hvis du vil arbejde videre med casen.

!!! warning "Åbn kun case-mappen"
    Agenten arbejder i den mappe, du åbner. Åbn aldrig hele din Dokumenter-mappe eller dit skrivebord som projekt.

## Trin 2: Åbn mappen som projekt

I OpenCode hedder en mappe, agenten arbejder i, et **projekt**.

1. Klik på **projektvælgeren** under tekstfeltet nederst til venstre. Den viser navnet på det projekt, der er åbent nu.
2. Vælg **Add project** (eller tryk ++ctrl+o++, på Mac ++cmd+o++).
3. Vælg mappen `case-lyngholt`, altså den mappe, hvor referaterne ligger direkte i.
4. Tjek, at `case-lyngholt` står i projektvælgeren, før du skriver noget.

![Projektvælgeren i OpenCode med projektet case-lyngholt og knappen Add project. Under tekstfeltet ses agentmenuen Build og modelvælgeren.](billeder/projektvaelger.png)

I tekstfeltet kan du også se to menuer, du får brug for: **agentmenuen** (her står Build) og **modelvælgeren** (her står DeepSeek V4.1 Flash Free).

!!! warning "To mapper med samme navn"
    Windows laver ofte en mappe inden i en mappe, når du pakker ud: `case-lyngholt\case-lyngholt`. Vælg den **inderste** mappe, hvor referaterne ligger. Vælger du den yderste, finder agenten ingen filer, og `opencode.json` virker ikke.

## Trin 3: Vælg en gratis model

Modellen er den AI, der tænker for agenten. Ved tekstfeltet finder du **modelvælgeren**.

1. Klik på modelvælgeren i tekstfeltet.
2. Skriv `deepseek` i søgefeltet øverst.
3. Vælg **DeepSeek V4.1 Flash Free**.

![Modelvælgeren i OpenCode med de gratis modeller. DeepSeek V4.1 Flash Free er valgt.](billeder/modelvaelger.png)

!!! tip "Hvorfor DeepSeek V4.1 Flash Free?"
    OpenCode starter med en anden model som standard (markeret med **Default**). Kurset bruger DeepSeek V4.1 Flash Free på kurset, fordi den ifølge OpenCodes oversigt ikke gemmer dine data og ikke bruger dem til træning. Det gør flere af de andre gratis modeller.

    Svarer DeepSeek ikke, så vælg **Hy4 flash Free**, som har samme vilkår. Læs mere på [Modeller og dine data](modeller-og-data.md).

De gratis modeller skifter løbende. Er DeepSeek V4.1 Flash Free og Hy4 flash Free ikke på listen længere, så spørg underviseren, hvilken model du skal bruge.

## Trin 4: Giv agenten opgaven

Skriv denne opgave i tekstfeltet og tryk Enter:

```text
Læs de tre referater i mappen. Lav en ny fil, beslutninger.md, med en tabel over alle beslutninger: dato for mødet, beslutning og hvem der er ansvarlig. Ret ikke i referaterne, og brug ikke de andre filer.
```

Agenten læser først de tre referater. Når den vil oprette `beslutninger.md`, stopper den og spørger dig om lov.

## Trin 5: Godkend den første skrivning

Læs, hvad agenten vil gøre. Den skal ville **oprette filen `beslutninger.md`** i case-mappen og ikke noget andet.

![Godkendelsen i OpenCode: Permission required, Modify files, beslutninger.md, med knapperne Deny, Allow always og Allow once.](billeder/godkendelse.png)

Boksen viser, hvilken type handling agenten vil udføre (her: ændre filer), og hvilken fil det gælder. Vælg **Allow once**. Det giver lov til netop denne ene handling. Næste gang agenten vil skrive, spørger den igen.

| Valg | Betyder |
| --- | --- |
| **Allow once** | Lov til netop denne ene handling. Brug det, mens du lærer |
| Allow always | Lov til denne type handling i projektet fremover |
| Deny | Nej. Du kan skrive, hvad agenten skal gøre i stedet |

Du lærer mere om valgene på [Godkend, hvad agenten må](godkendelser.md).

## Trin 6: Kontrollér resultatet mod kilden

En agent kan tage fejl, også i små opgaver. Derfor kontrollerer du altid mindst én ting selv.

1. Åbn `beslutninger.md` i Notesblok (Windows) eller TextEdit (Mac).
2. Vælg én beslutning i tabellen, f.eks. datoen for julefrokosten.
3. Åbn det referat, beslutningen kommer fra, og find stedet.
4. Står det samme begge steder? Er det den rigtige person, der er ansvarlig?

??? success "Facit: hvad tabellen skal indeholde"
    Referaterne har elleve beslutninger i alt:

    | Møde | Beslutning | Ansvarlig |
    | --- | --- | --- |
    | 7. okt. | Nyhedsbrevet sendes den første tirsdag i måneden | Aisha |
    | 7. okt. | Alle sender favoritdesign senest 9. okt., Mette vælger | Mette |
    | 7. okt. | Datoer for julefrokost undersøges med Salg | Peter |
    | 21. okt. | Julefrokost fredag 4. december 2026, lokale bookes | Lone |
    | 21. okt. | LinkedIn-opslag tirsdag og torsdag, plan for fire uger | Jonas |
    | 21. okt. | Udkast til kundeundersøgelse med højst 8 spørgsmål | Lone |
    | 4. nov. | Kundeundersøgelsen sendes mandag 16. november | Lone |
    | 4. nov. | Design 2 og budget præsenteres for direktionen 12. november. Ikke godkendt endnu | Mette |
    | 4. nov. | Jonas skriver tirsdagsopslag, Aisha torsdagsopslag | Jonas og Aisha |
    | 4. nov. | Invitation til julefrokost, tilmelding senest 20. november | Peter |
    | 4. nov. | Decembernyhedsbrevet sendes tirsdag 8. december | Aisha |

    Kaffemaskinen er ikke en beslutning, så den bør ikke stå i tabellen. At Mette har valgt design nummer 2, er en opfølgning, men nogle modeller tager det med som en beslutning. Har agenten et andet antal, så se efter, om den har udeladt, delt eller slået punkter sammen. Det er netop den slags, du skal holde øje med.

!!! info "Hvad er en .md-fil?"
    `.md` står for Markdown. Det er almindelig tekst med enkle tegn til formatering, f.eks. `|` til tabeller. Agenter er gode til Markdown, og du kan altid bede om resultatet i et andet format bagefter.

## Trin 7: Bed om en rettelse

Skriv videre i samme samtale:

```text
Tilføj en kolonne med en frist for hver beslutning. Står der ingen frist i referatet, så skriv "ikke angivet".
```

Agenten spørger igen, før den retter i filen. Vælg **Allow once** og kontrollér én frist mod referatet.

## Trin 8: Start din regelkladde

Se på de to opgaver, du skrev. Nogle af ordene handler ikke om netop denne opgave, men om hvordan agenten altid skal arbejde i casen: "Ret ikke i referaterne" og "Står der ingen frist, så skriv ikke angivet".

Dem kommer du til at skrive igen og igen. Derfor gemmer du dem nu:

1. Lav en ny fil i mappen `case-lyngholt`, og kald den `regler-kladde.md`. Brug Notesblok (Windows) eller TextEdit (Mac).
2. Skriv de regler, du har brugt indtil nu:

```markdown
# Regler for casen Lyngholt Tæpper
- Ret aldrig i referaterne
- Står der ikke en frist, så skriv "ikke angivet"
```

Kladden gør ingenting endnu. Agenten læser den ikke af sig selv. Omdøber du den til `AGENTS.md`, læser agenten den ved hver opgave i mappen. Så slipper du for at skrive reglerne igen.

!!! example "Tjekliste"
    - [ ] Jeg har åbnet case-mappen som projekt
    - [ ] Jeg har valgt en gratis model
    - [ ] Jeg har godkendt den første skrivning med Allow once
    - [ ] Jeg har kontrolleret mindst én beslutning mod referatet
    - [ ] Jeg har bedt om en rettelse i samme samtale
    - [ ] Jeg har startet `regler-kladde.md` med mine første regler
