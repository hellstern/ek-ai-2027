# Anvendelse af kunstig intelligens (Vf26)

Kursusmaterialer til akademimodulet Anvendelse af kunstig intelligens på EK. Sitet bygges med MkDocs Material, og oversigtsslides bygges med Marp. Begge udgives på GitHub Pages via GitHub Actions.

## Struktur

```
.
├── mkdocs.yml                 # Sitets opsætning og menu
├── docs/                      # Indholdet på sitet (Markdown)
│   ├── index.md               # Forside
│   ├── kursusplan.md
│   ├── gange/                 # Én side pr. undervisningsgang
│   ├── projekt/               # Eksamen, AI-mulighedskort, casekatalog, GitHub-guide
│   ├── studieordning/
│   ├── vaerktoejer.md
│   └── stylesheets/ek.css     # EK-farver og typografi
├── slides/                    # Marp-slides (bygges til docs/slides/)
│   ├── ek-theme.css           # Marp-tema i EK-farver
│   └── gang-1.md ... gang-11.md
├── projekter/obsidian-local-rag/  # Kilden til obsidian-local-rag.zip i docs/materialer
├── scripts/lav_pdf.py         # Laver udfyldbare PDF-arbejdsark til docs/pdf/
└── .github/workflows/deploy.yml
```

## Udgiv på GitHub Pages

1. Opret et repository på GitHub og push indholdet til `main`.
2. Gå til **Settings > Pages** og vælg **Source: GitHub Actions**.
3. Hvert push til `main` bygger slides og site og udgiver dem.
4. Indsæt sitets adresse i `site_url` i `mkdocs.yml`.

Med en gratis GitHub-konto kræver Pages et offentligt repository.

## Arbejd lokalt

```bash
pip install -r requirements.txt
python scripts/lav_pdf.py
npx @marp-team/marp-cli --input-dir slides --output docs/slides --theme-set slides/ek-theme.css --html
mkdocs serve
```

Åbn http://127.0.0.1:8000.

Slides kan også redigeres med live-preview i VS Code med udvidelsen **Marp for VS Code**. Temaet er sat op i `.vscode/settings.json`.

## Design

Farverne følger EK's designguide: Business Blue `#0038A8`, Focus Blue `#0C53ED`, Daylight `#F8EDCA`, Sunlit Energy `#E8D285`, Academic Fire `#FE4C61` og Poolside Study `#33ABB5`. Tekst i Pencil Grey `#333333`.

Overskrifter starter i serif kursiv og slutter i regular, som i designguiden. Skriv fx:

```markdown
# *Gang 1:* AI-grundforståelse og prompting
```

Sitet bruger systemskrifter (Aptos Serif, Calibri og fallbacks) og henter ikke skrifter fra Google.

Vil du bruge EK's logo, så hent det fra ek.dk, læg det i `docs/assets/` og angiv det under `theme.logo` i `mkdocs.yml`.
