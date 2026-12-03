# Kom i gang med Claude Code via API-nøgle

**Guide til kurset Anvendelse af kunstig intelligens · EK · Tue Hellstern**

Denne vejledning er til dig, der ikke har et betalt Claude-abonnement (Pro, Max, Team eller Enterprise). Du opretter i stedet en gratis konto i Claude Console, får en lille startkredit og bruger en API-nøgle til at logge Claude Code ind. Det tager cirka 10 minutter.

**Godt at vide før du starter**

- Den gratis claude.ai-konto giver ikke adgang til Claude Code. Du skal bruge Claude Console, som er et separat produkt.
- Nye Console-konti får en engangskredit (typisk omkring 5 dollars). Den fornyes ikke og udløber efter 14 dage.
- Når kreditten er brugt, stopper det, medmindre du selv tilføjer betaling. Du bliver ikke trukket penge uden at have tilføjet et betalingskort.
- Du skal have en terminal (Terminal på Mac, PowerShell på Windows) og en kodeeditor, fx VS Code.

## Trin 1: Opret en konto i Claude Console

1. Gå til **platform.claude.com** og klik på tilmeld.
2. Brug din e-mail. Har du allerede en claude.ai-konto, følger den ikke automatisk med, så du skal muligvis registrere dig igen med samme adresse.
3. Nogle bliver bedt om at bekræfte et telefonnummer. Gør det.

Startkreditten bliver lagt ind automatisk. Der er ingen kode, du skal indtaste.

## Trin 2: Tjek at kreditten er der

1. Åbn **Billing** i menuen i Console.
2. Se at der står en saldo større end 0.
3. Tilføj **ikke** et betalingskort, medmindre du bevidst vil betale for mere forbrug.

Står saldoen på 0, vil resten af vejledningen ikke virke. Kontakt mig på tuhe@ek.dk.

## Trin 3: Opret din API-nøgle (pas på her)

1. Gå til **Settings > API Keys** og klik for at oprette en ny nøgle.
2. Giv den et navn, du kan genkende, fx `kursus-claude-code`.
3. Nøglen vises **kun én gang**. Kopiér den med det samme og gem den et sikkert sted, fx i en password manager.

Lukker du vinduet uden at kopiere, skal du oprette en ny nøgle. Del aldrig nøglen med andre, og læg den aldrig i kode, du uploader til GitHub. Alle med nøglen kan bruge din kredit.

## Trin 4: Installér Claude Code

**Mac, Linux eller WSL** (i Terminal):

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Windows** (i PowerShell):

```powershell
irm https://claude.ai/install.ps1 | iex
```

Alternativt med npm, hvis du har Node.js 22 eller nyere:

```bash
npm install -g @anthropic-ai/claude-code
```

Tjek at installationen virker:

```bash
claude --version
```

## Trin 5: Sæt din API-nøgle op

Erstat `sk-ant-...` med din egen nøgle.

**Mac og Linux:**

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

Vil du ikke skrive det hver gang, så tilføj linjen nederst i `~/.zshrc` (Mac) eller `~/.bashrc` (Linux) og åbn en ny terminal.

**Windows PowerShell:**

```powershell
$env:ANTHROPIC_API_KEY="sk-ant-..."
```

Det gælder kun det aktuelle vindue. Vil du gemme den permanent, kan du bruge:

```powershell
setx ANTHROPIC_API_KEY "sk-ant-..."
```

og derefter åbne et nyt PowerShell-vindue.

## Trin 6: Start Claude Code og bekræft

1. Gå ind i en projektmappe (ikke din hjemmemappe):

```bash
cd sti/til/dit-projekt
claude
```

2. Claude Code spørger én gang, om du vil godkende API-nøglen. Svar ja.
3. Skriv `/status` inde i Claude Code. Står der, at du bruger `ANTHROPIC_API_KEY`, kører du på din Console-kredit.

Virker noget ikke, så kør `claude doctor` i terminalen. Den viser hvad der er galt med installationen eller opsætningen.

## Spar på kreditten

- Startkreditten rækker typisk til omkring et dusin almindelige arbejdssessioner, afhængigt af model og hvor meget kode Claude skal læse.
- Lange samtaler koster mere, fordi hele samtalen læses igen ved hvert svar. Start en ny samtale (`/clear`) når du skifter opgave.
- Brug gerne en mindre model til simple opgaver. Skift model med `/model`.
- Hold øje med saldoen under **Billing** i Console.

## Hvis kreditten løber tør

Du har tre muligheder:

1. Fortsæt kurset med de dele, der ikke kræver Claude Code.
2. Tilføj betaling i Console og betal efter forbrug.
3. Køb et Claude Pro-abonnement og log ind i Claude Code med det i stedet (kør `/logout` og derefter `claude` igen, og vælg claude.ai-login).
