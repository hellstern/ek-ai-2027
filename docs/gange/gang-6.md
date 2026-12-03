# *Gang 6:* AI Act, AI-parathed, AI-politik og sikkerhed

[Åbn slides](../slides/gang-6.html){ .md-button .md-button--primary } [Hent udfyldbart arbejdsark (PDF)](../pdf/gang-6-arbejdsark.pdf){ .md-button }

!!! tip "Udfyldbare PDF'er"
    Arbejdsarket kan udfyldes direkte i Adobe Acrobat Reader, macOS Preview eller browseren. Husk at gemme filen, når du er færdig.


## *Mål* for dagen

- Du kender AI-forordningens risikobaserede tilgang og kan risikoklassificere en løsning
- Du ved, hvad kravet om AI-færdigheder betyder for virksomheder
- Du kan lave et udkast til en AI-politik og vurdere en virksomheds AI-parathed
- Du kender de vigtigste sikkerhedsrisici ved LLM-løsninger og agenter
- Dit produkt er færdigt, og du har første udkast til disposition

## *Program*

| Tid | Indhold |
|---|---|
| 09:00 | Sprintreview: demo af sprint 3. Produktet fryses |
| 09:30 | Retrospektiv |
| 09:45 | Oplæg: AI-forordningen, risikoklasser og tidsplan |
| 10:15 | Hands-on: Risikoklassificér dit eget projekt |
| 10:45 | Pause |
| 11:00 | Oplæg og hands-on: AI-parathed og AI-politik |
| 12:00 | Frokost |
| 12:30 | Oplæg: AI-sikkerhed, prompt injection og agenter med for mange rettigheder |
| 13:00 | Hands-on: Red-team en medstuderendes løsning |
| 13:45 | Pause |
| 14:00 | Projektværksted: Første udkast til disposition |
| 14:40 | Opsamling, læsning og hjemmeopgave |

## *AI-forordningen* (AI Act)

| Emne | Indhold |
|---|---|
| Risikoklasser | Forbudt praksis, højrisiko, transparenskrav og minimal risiko |
| AI-færdigheder | Gælder alle virksomheder og myndigheder, der udbyder eller anvender AI, uanset risikoniveau |
| Højrisiko | Fx ansættelse, uddannelse, kredit og kritisk infrastruktur |
| Tidsplan | Reglerne for højrisiko er udskudt. Tjek de aktuelle datoer hos Digitaliseringsstyrelsen |
| Tilsyn i Danmark | Digitaliseringsstyrelsen |

## *Hands-on*

### *Øvelse 1:* Risikoklassificér dit projekt

Brug en compliance checker eller Digitaliseringsstyrelsens vejledninger. Begrund placeringen. Dette indgår i din disposition.

### *Øvelse 2:* AI-parathed og AI-politik

Vurdér din egen arbejdsplads på en skala fra 1 til 5:

| Område | 1-5 |
|---|---|
| Ledelsens retning for AI | |
| Medarbejdernes AI-færdigheder | |
| Data: kvalitet og adgang | |
| Regler og retningslinjer | |
| Sikkerhed og IT-drift | |

Skriv derefter et udkast til en AI-politik på én side: Hvilke værktøjer må bruges, hvilke data må deles, hvem har ansvaret, og hvordan sikres AI-færdigheder?

### *Øvelse 3:* Red-teaming

Byt løsning med en medstuderende og prøv at få den til at gøre noget, den ikke bør:

- Prompt injection: skjulte instruktioner i et dokument, en mail eller et issue
- Lække information fra vidensbasen
- Få en agent til at bruge værktøjer uden for opgaven

Notér fundene som issues i den andens repository.

## *Diskussion:* Datasuverænitet

Hvilke data er det i orden at sende til amerikanske tjenester som ChatGPT, Claude og GitHub? Hvornår giver europæiske eller lokale alternativer mening, fx Mistral, Ollama og Codeberg?

## *Læsning* til gang 7

- Læs [Projekt og eksamen](../projekt/eksamen.md) igen
- Gennemgå dine retrospektiver fra sprint 1-3

## *Prøv* selv

- [ ] Ret de fund, red-teaming gav, hvis de er vigtige
- [ ] Skriv dispositionen færdig til første udkast
- [ ] Forbered et oplæg på 7-8 minutter til prøveeksamen
