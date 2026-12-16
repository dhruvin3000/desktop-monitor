# Desktop Monitor Launcher (PowerShell)
# Run with: .\Start-Monitor.ps1

$ErrorActionPreference = "Stop"
$ProjectRoot = $PSScriptRoot

Write-Host "=== Desktop Monitor Launcher ===" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Install Python 3.12+ first." -ForegroundColor Red
    pause
    exit 1
}

# Check if already running
$existing = Get-Process python,pythonw -ErrorAction SilentlyContinue | 
    Where-Object { $_.MainModule.FileName -like "*desktop-monitor*" -or 
                   $_.CommandLine -like "*main.py*" }

if ($existing) {
    Write-Host "⚠ Desktop Monitor is already running (PID: $($existing.Id))" -ForegroundColor Yellow
    Write-Host ""
    $choice = Read-Host "Kill existing instance and restart? (y/n)"
    if ($choice -eq 'y') {
        $existing | Stop-Process -Force
        Start-Sleep -Seconds 1
        Write-Host "✓ Stopped existing instance" -ForegroundColor Green
    } else {
        Write-Host "Exiting..." -ForegroundColor Gray
        exit 0
    }
}

# Check dependencies
Write-Host ""
Write-Host "Checking dependencies..." -ForegroundColor Cyan
$reqFile = Join-Path $ProjectRoot "requirements.txt"

if (Test-Path $reqFile) {
    $missing = @()
    Get-Content $reqFile | ForEach-Object {
        $pkg = ($_ -split '>=')[0].Trim()
        if ($pkg) {
            $check = python -c "import $($pkg.ToLower())" 2>&1
            if ($LASTEXITCODE -ne 0) {
                $missing += $pkg
            }
        }
    }
    
    if ($missing.Count -gt 0) {
        Write-Host "✗ Missing packages: $($missing -join ', ')" -ForegroundColor Red
        Write-Host ""
        $install = Read-Host "Install missing packages now? (y/n)"
        if ($install -eq 'y') {
            Write-Host "Installing..." -ForegroundColor Cyan
            pip install -r $reqFile
            if ($LASTEXITCODE -eq 0) {
                Write-Host "✓ Dependencies installed" -ForegroundColor Green
            } else {
                Write-Host "✗ Installation failed" -ForegroundColor Red
                pause
                exit 1
            }
        } else {
            Write-Host "Cannot start without dependencies." -ForegroundColor Red
            pause
            exit 1
        }
    } else {
        Write-Host "✓ All dependencies installed" -ForegroundColor Green
    }
}

# Launch widget
Write-Host ""
Write-Host "Launching Desktop Monitor..." -ForegroundColor Cyan
Set-Location $ProjectRoot

$process = Start-Process -FilePath "pythonw" -ArgumentList "main.py" -WindowStyle Hidden -PassThru
Start-Sleep -Seconds 2

# Verify launch
if ($process.HasExited) {
    Write-Host "✗ Widget crashed on startup. Check for errors:" -ForegroundColor Red
    Write-Host ""
    python main.py
    pause
    exit 1
}

Write-Host "✓ Desktop Monitor started (PID: $($process.Id))" -ForegroundColor Green
Write-Host ""
Write-Host "Look for the nav bar at the top-right of your screen." -ForegroundColor Cyan
Write-Host "To stop: run Stop-Monitor.ps1 or kill PID $($process.Id)" -ForegroundColor Gray
Write-Host ""
Start-Sleep -Seconds 3
