# Installerer obsidian-local-rag i et separat Python-miljø (.venv) og opretter .env.
param([string]$Python = "python")
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

try { $ver = & $Python -c "import sys; print('%d.%d' % sys.version_info[:2])" }
catch { Write-Host "Python blev ikke fundet. Installér Python 3.12, eller angiv stien med -Python." -ForegroundColor Red; exit 1 }
if ([version]$ver -lt [version]"3.10") { Write-Host "Python $ver er for gammel. Brug Python 3.12." -ForegroundColor Red; exit 1 }
Write-Host "Bruger Python $ver"

if (-not (Test-Path ".venv")) { & $Python -m venv .venv }
$Py = Join-Path $Root ".venv\Scripts\python.exe"
& $Py -m pip install --upgrade pip --quiet
& $Py -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { Write-Host "Installationen af pakker fejlede." -ForegroundColor Red; exit 1 }

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Oprettet .env. Ret VAULT_PATH og DATA_DIR med: notepad .env" -ForegroundColor Yellow
}
Write-Host "Installationen er færdig." -ForegroundColor Green
