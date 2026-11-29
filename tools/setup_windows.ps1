# One-Click Windows Setup Script for ETS2 India Mod
# Run inside PowerShell from the cloned repo root:
#   powershell -ExecutionPolicy Bypass -File .\tools\setup_windows.ps1

$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$ModPackage = Join-Path $RepoRoot "mod_package"
$Ets2Docs = Join-Path $env:USERPROFILE "Documents\Euro Truck Simulator 2"
$ModTarget = Join-Path $Ets2Docs "mod\india_tirupati_hyd"
$ConfigFile = Join-Path $Ets2Docs "config.cfg"

Write-Host "=== ETS2 India Mod Windows Setup ===" -ForegroundColor Cyan

# 1. Ensure ETS2 mod folder exists and create directory junction
New-Item -ItemType Directory -Force -Path (Join-Path $Ets2Docs "mod") | Out-Null
if (Test-Path $ModTarget) {
    Write-Host "[OK] Mod link already exists: $ModTarget" -ForegroundColor Green
} else {
    cmd /c mklink /J "`"$ModTarget`"" "`"$ModPackage`"" | Out-Null
    Write-Host "[OK] Linked mod_package -> $ModTarget" -ForegroundColor Green
}

# 2. Enable g_developer and g_console in config.cfg
if (Test-Path $ConfigFile) {
    $cfg = Get-Content $ConfigFile -Raw
    $cfg = $cfg -replace 'uset g_developer "0"', 'uset g_developer "1"'
    $cfg = $cfg -replace 'uset g_console "0"', 'uset g_console "1"'
    Set-Content -Path $ConfigFile -Value $cfg -NoNewline
    Write-Host "[OK] Enabled g_developer and g_console in config.cfg" -ForegroundColor Green
} else {
    Write-Host "[WARN] config.cfg not found yet. Launch ETS2 once, then re-run this script." -ForegroundColor Yellow
}

# 3. Create Map Editor (-edit) Desktop Shortcut if ETS2 executable exists
$Ets2ExeCandidates = @(
    "C:\Program Files (x86)\Steam\steamapps\common\Euro Truck Simulator 2\bin\win_x64\eurotrucks2.exe",
    "D:\SteamLibrary\steamapps\common\Euro Truck Simulator 2\bin\win_x64\eurotrucks2.exe"
)
$Ets2Exe = $Ets2ExeCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1

if ($Ets2Exe) {
    $Desktop = [Environment]::GetFolderPath("Desktop")
    $ShortcutPath = Join-Path $Desktop "ETS2 India Map Editor.lnk"
    $WshShell = New-Object -ComObject WScript.Shell
    $Shortcut = $WshShell.CreateShortcut($ShortcutPath)
    $Shortcut.TargetPath = $Ets2Exe
    $Shortcut.Arguments = "-edit"
    $Shortcut.WorkingDirectory = Split-Path $Ets2Exe
    $Shortcut.Save()
    Write-Host "[OK] Created Desktop shortcut: $ShortcutPath" -ForegroundColor Green
} else {
    Write-Host "[WARN] eurotrucks2.exe not found yet. Finish Steam download, then re-run." -ForegroundColor Yellow
}

Write-Host "Setup complete!" -ForegroundColor Cyan
