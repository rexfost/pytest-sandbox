# builds dist/sandbox-gui.exe, needs: pip install -e ".[build]"

$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

python -m PyInstaller --noconfirm --clean --onefile --windowed `
    --name sandbox-gui `
    --paths src `
    gui/app.py

if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "done: dist\sandbox-gui.exe"
