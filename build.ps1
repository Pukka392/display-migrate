# 1. Clean up old builds
If (Test-Path "./dist") { Remove-Item -Recurse -Force ./dist }
If (Test-Path "./build") { Remove-Item -Recurse -Force ./build }

# 2. Run PyInstaller with our specific garage-office settings
Write-Host "Building DisplayMigrate.exe..." -ForegroundColor Cyan
./venv/Scripts/pyinstaller --noconsole --onefile --uac-admin --name "DisplayMigrate" display-migrate.pyw

# 3. Check if successful
if ($?) {
    Write-Host "Build Successful! File is in ./dist/DisplayMigrate.exe" -ForegroundColor Green
} else {
    Write-Host "Build Failed." -ForegroundColor Red
}