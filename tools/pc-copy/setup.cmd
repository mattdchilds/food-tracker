@echo off
rem Double-click once: the copy program starts now and with Windows, and the phone can reach it over Tailscale.
rem To undo: delete "Meal library copy" from the Startup folder and run  tailscale serve --https=8445 off
setlocal
set "HERE=%~dp0"
powershell -NoProfile -Command "$l=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Startup')) 'Meal library copy.lnk')); $l.TargetPath=\"$env:SystemRoot\System32\conhost.exe\"; $l.Arguments='--headless cmd.exe /c \"'+$env:HERE+'start.cmd\"'; $l.WorkingDirectory=$env:HERE; $l.WindowStyle=7; $l.Save(); Start-Process $l.TargetPath -ArgumentList $l.Arguments -WindowStyle Hidden"
if errorlevel 1 goto bad
tailscale serve --bg --https=8445 http://127.0.0.1:8781
if errorlevel 1 goto bad
"%SystemRoot%\System32\curl.exe" -s -f --retry 10 --retry-delay 1 --retry-connrefused http://127.0.0.1:8781/status >nul || goto bad
echo.
echo Ready. Now on the phone: Library, and tick "Keep a copy on my PC".
pause
exit /b 0
:bad
echo.
echo Something above did not work. Nothing on the phone changes until it does.
pause
exit /b 1
