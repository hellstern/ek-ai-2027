---
marp: true
theme: ek
paginate: true
size: 16:9
footer: EK · Anvendelse af kunstig intelligens · Gang 9
---

<!-- _class: forside -->
<!-- _paginate: false -->

# *Gang 9:* Test i praksis og MCP til Power BI og ERP

## Hvordan ved du, at svaret er rigtigt?

---

<style scoped>
table { font-size: 0.74em; }
</style>

## *Aftenens* program

| Tid | Indhold |
|---|---|
| 17:00 | Sprintreview |
| 17:30 | Retrospektiv og sprint 3 |
| 17:45 | Fra testplan til tal |
| 18:00 | Øvelse 1: Kør din testplan |
| 18:35 | Pause med mad |
| 19:05 | MCP til forretningssystemer, med demo |
| 19:30 | Øvelse 2: Spørg Ravnsøs data via MCP |
| 20:15 | Øvelse 3: Rettighedskort for en økonomiagent |
| 20:30 | Projektværksted |
| 20:45 | Opsamling og hjemmeopgave |

---

## *"Det virker"* betyder tal

| Mål | Eksempel |
|---|---|
| Træfsikkerhed | 17 af 20 = 85 % |
| Farlige fejl | 1: gaslugt sat til almindelig |
| Konsistens | 18 af 20 ens i tre kørsler |
| Sammenligning | Fast regel: 12 af 20 |

---

## *Når en test fejler*

1. Find fejlen: data, prompt, skill, model eller kode
2. Ret én ting ad gangen
3. Kør hele testen igen
4. Skriv version og resultat i `docs/test.md`

---

## *MCP* til forretningssystemer

- Gang 6: GitHub og filsystem
- I aften: BI-løsningen og økonomisystemet
- To spor: Microsoft og open source
- Samme stikkontakt, andre apparater
- Samme regel: hver server er en ny dør ind

---

<style scoped>
table { font-size: 0.7em; }
</style>

## *Power BI:* to MCP-servere

| | Modeling MCP (lokal) | Remote MCP (hostet) |
|---|---|---|
| Arbejder på | Power BI Desktop, PBIP, Fabric | Modeller i Power BI-tjenesten |
| Kan | Ændre modellen, skrive DAX, lave målinger | Besvare spørgsmål med DAX |
| Bruges til | Udvikling | Analyse |
| Kræver | Windows | Administrator slår MCP til |

Begge er i public preview

---

<style scoped>
table { font-size: 0.7em; }
</style>

## *Open source:* DuckDB, Metabase og Superset

| | Kører | MCP |
|---|---|---|
| DuckDB | På din computer, én fil | Open source-server, kun læsning |
| Metabase | Egen server eller cloud | Indbygget |
| Superset | Egen server | Indbygget |

Uden semantisk lag skal assistenten gætte definitionerne

---

<style scoped>
table { font-size: 0.7em; }
</style>

## *ERP* og økonomisystemer

| System | MCP |
|---|---|
| Business Central | Indbygget. Læseadgang som standard |
| Dynamics 365 Finance og Supply Chain | ERP MCP-server i preview. Agenten har brugerens rettigheder |
| Odoo | Community er open source. Moduler og open source-servere |
| e-conomic, Dinero, Uniconta | Tredjeparter, eller via Power BI |

---

## *Øvelse 2:* Facit først

1. Find selv svaret på spørgsmål 1, 2 og 5
2. Kobl assistenten på: Power BI eller DuckDB
3. Stil seks spørgsmål, og skriv svar og DAX ned
4. Find dataproblemet i `kategori`, ret det eller skriv en instruks, og spørg igen

---

<!-- _class: kapitel -->

> "Kan AI ikke bare tjekke fakturaerne mod sagerne og godkende dem, hvis beløbet er under 5.000 kr.?"

Ali Sørensen, driftsleder

---

## *Rettighedskort* for en økonomiagent

- Må læse
- Må skrive
- Må aldrig
- Hvornår godkender et menneske?
- Ejer og log

---

<!-- _class: forside -->

# *Til* næste gang

- Sprint 3: Ret de vigtigste fund, og kør testen igen
- Red-teaming hjemme med en makker
- Udkast til disposition og tabellen over kursets emner
- Tag 3-5 billeder eller PDF'er med fra dit arbejde
