@echo off
echo === Magic Wizard System Check ===
echo.
python --version
if errorlevel 1 (
  echo Python NOT found. Please install as described in setup_windows.bat
) else (
  echo Python is installed and ready!
)
echo.
echo Checking folders...
if exist "MyTreasures" (echo MyTreasures folder: OK) else (echo MyTreasures folder: Missing - will create on launch)
if exist "app" (echo app folder: OK) else (echo app folder: Missing - will create on launch)
echo.
echo System check complete. If Python is good, double-click START_HERE.bat
echo.
pause
