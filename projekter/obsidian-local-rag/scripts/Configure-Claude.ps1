# Laver forbindelsen til Claude Desktop. Uden -Apply laves kun en fil til gennemsyn.
param([switch]$Apply)
$Root = Split-Path -Parent $PSScriptRoot
$Py = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $Py)) { Write-Host "Kør først .\scripts\Install.ps1" -ForegroundColor Red; exit 1 }
if ($Apply) { & $Py (Join-Path $Root "cli.py") configure --apply } else { & $Py (Join-Path $Root "cli.py") configure }
exit $LASTEXITCODE
