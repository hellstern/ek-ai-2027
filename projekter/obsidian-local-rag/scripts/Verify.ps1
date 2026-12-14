$Root = Split-Path -Parent $PSScriptRoot
$Py = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $Py)) { Write-Host "Kør først .\scripts\Install.ps1" -ForegroundColor Red; exit 1 }
& $Py (Join-Path $Root "cli.py") verify
exit $LASTEXITCODE
