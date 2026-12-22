@echo off
rem The meal library's copy on this PC (http://localhost:8781/status). setup.cmd makes Windows run this at every start.
rem Windowless:  conhost.exe --headless cmd.exe /c "I:\food-tracker\tools\pc-copy\start.cmd"
setlocal
netstat -ano -p TCP | findstr /r /c:":8781 .*LISTENING" >nul && exit /b 0
if not exist "%~dp0data" mkdir "%~dp0data"
"%LOCALAPPDATA%\Programs\Python\Python313\python.exe" -u "%~dp0serve.py" >"%~dp0data\server.log" 2>&1
