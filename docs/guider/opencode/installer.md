# Installér OpenCode

!!! info "Version"
    Kurset bruger **OpenCode 2 Desktop**, altså skrivebordsprogrammet i version 2. Vejledningen er skrevet til version **2.4.2** fra 26. november 2026. Nyere versioner kan se lidt anderledes ud.

    Versionen er vigtig, fordi indstillingsfilen `opencode.json` skrives på en anden måde i OpenCode 2 end i OpenCode 1. Eksemplerne på kurset virker kun i OpenCode 2.

Du installerer skrivebordsprogrammet som ethvert andet program. Det tager cirka 10 minutter, og du skal ikke bruge kommandolinjen.

## Det skal du bruge

- En computer med Windows eller macOS (Linux virker også)
- Internetforbindelse
- Lov til at installere programmer på computeren. Har du en arbejdscomputer, kan it-afdelingen have spærret for det
- Ingen konto, ingen API-nøgle og intet kreditkort. OpenCode har gratis modeller indbygget

## Trin 1: Hent programmet

1. Gå til [opencode.ai/download](https://opencode.ai/download).
2. Vælg din computer:
    - **Windows:** Vælg Windows (x64). Har du en nyere bærbar med Snapdragon-processor, så vælg ARM64.
    - **Mac:** Vælg Apple silicon, hvis din Mac har en M1, M2, M3 eller nyere chip. Ellers Intel. Er du i tvivl, så klik på æblet øverst til venstre og vælg **Om denne Mac**.

## Trin 2: Installér

=== "Windows"

    1. Åbn den hentede `.exe`-fil.
    2. Følg installationen.
    3. Start OpenCode fra Start-menuen.

=== "Mac"

    1. Åbn den hentede `.dmg`-fil.
    2. Træk OpenCode over i mappen **Programmer**.
    3. Start OpenCode fra mappen Programmer eller via Spotlight (Cmd+mellemrum, skriv "OpenCode").

!!! warning "Hvis installationen bliver blokeret"
    Viser Windows eller macOS en advarsel, eller må du ikke installere programmet, så **stop her og spring ikke advarslen over**. Det gælder især på en arbejdscomputer.

    - **På kurset:** Kontakt underviseren. Send et skærmbillede af beskeden.
    - **På en arbejdscomputer:** Kontakt jeres it-support og fortæl, at du skal bruge OpenCode Desktop fra [opencode.ai/download](https://opencode.ai/download) til et kursus.

    Imens kan du læse videre i [Modeller og dine data](modeller-og-data.md).

## Trin 3: Tjek, at det virker

Når OpenCode starter, ser du en startskærm. Herfra kan du åbne et projekt, altså en mappe, som agenten skal arbejde i. Det gør du på næste side.

Tjek også versionen under **Indstillinger** eller **Om** i programmet. Den skal begynde med 2.

!!! tip "Opdateringer"
    OpenCode udkommer med nye versioner ofte. Sig ja, når programmet tilbyder at opdatere. Ser en knap anderledes ud end beskrevet her, er det sandsynligvis fordi, din version er nyere.

## Vil du hellere bruge terminalen?

OpenCode findes også som terminalprogram, hvor du styrer alt med tekstkommandoer. Det er ikke nødvendigt på kurset. Er du nysgerrig, så se [dokumentationen på opencode.ai](https://opencode.ai/docs/).

!!! example "Tjekliste"
    - [ ] OpenCode 2 Desktop er installeret
    - [ ] Programmet starter og viser startskærmen
    - [ ] Versionen begynder med 2
