# Stop Desktop Monitor (PowerShell)

Write-Host "=== Desktop Monitor Stopper ===" -ForegroundColor Cyan
Write-Host ""

$processes = Get-Process python,pythonw -ErrorAction SilentlyContinue

if (!$processes) {
    Write-Host "No Python processes running." -ForegroundColor Gray
    Start-Sleep -Seconds 2
    exit 0
}

Write-Host "Found $($processes.Count) Python process(es):" -ForegroundColor Yellow
$processes | ForEach-Object {
    Write-Host "  PID $($_.Id): $($_.Name) - WorkingSet: $([math]::Round($_.WorkingSet64/1MB, 1)) MB"
}

Write-Host ""
$confirm = Read-Host "Stop all Python processes? (y/n)"

if ($confirm -eq 'y') {
    $processes | Stop-Process -Force
    Write-Host "✓ Stopped all Python processes" -ForegroundColor Green
} else {
    Write-Host "Cancelled." -ForegroundColor Gray
}

Start-Sleep -Seconds 2
