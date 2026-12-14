# obsidian-local-rag

Lokal søgning i dine Obsidian-noter, som Claude Desktop kan bruge via MCP. Noterne indekseres på din egen computer med Ollama (`nomic-embed-text`) og ChromaDB.

Lavet af Tue Hellstern til kurset Anvendelse af kunstig intelligens på EK. Den fulde vejledning står i kursets guide: **Brug dine Obsidian-noter med AI**.

## Kort fortalt (Windows)

```powershell
.\scripts\Install.ps1
notepad .env                      # ret VAULT_PATH og DATA_DIR
ollama pull nomic-embed-text
.\scripts\Verify.ps1
.\scripts\Index.ps1
.\scripts\Configure-Claude.ps1 -Apply
```

Luk Claude Desktop helt, og åbn det igen.

## Mac og Linux

```sh
sh scripts/install.sh
open -e .env                      # ret VAULT_PATH og DATA_DIR
ollama pull nomic-embed-text
sh scripts/verify.sh
sh scripts/index.sh
sh scripts/configure-claude.sh --apply
```

## Værktøjer i Claude

| Værktøj | Gør |
|---|---|
| `search_notes` | Søger efter betydning og returnerer tekstbidder med filnavn og linjer |
| `read_note` | Læser en hel note med linjenumre og en kontrolværdi |
| `list_notes` | Viser de noter, løsningen må læse |
| `index_status` | Viser vault, antal noter og tekstbidder |
| `refresh_index` | Opdaterer søgeindekset |
| `write_note` | Kun når `ALLOW_WRITES=true`. Skriver kun i `WRITE_SUBDIR`, kræver kontrolværdien ved ændringer og gemmer en sikkerhedskopi |

## Sikkerhed

- Læser kun `.md`-filer i `VAULT_PATH`. Skjulte mapper (fx `.obsidian`) og mapper i `EXCLUDE_DIRS` springes over.
- Stier uden for vaulten afvises.
- `DATA_DIR` skal ligge uden for vaulten.
- Søgning og embeddings er lokale. De tekststykker, Claude henter, sendes til Claude.

## Filer

| Fil | Indhold |
|---|---|
| `server.py` | MCP-serveren, som Claude Desktop starter |
| `cli.py` | Kontrol, indeksering og opsætning af Claude Desktop |
| `rag/` | Indstillinger, noter, embeddings og søgeindeks |
| `scripts/` | Scripts til Windows (`.ps1`) og Mac/Linux (`.sh`) |
