@echo off
echo Starting the Magic Income Wizard...
cd /d "%~dp0"
python app\main.py
if errorlevel 1 (
  echo.
  echo The app did not start. Possible reasons:
  echo - Python installation issue
  echo - Run setup_windows.bat again
  echo - Or check TROUBLESHOOTING.md
  echo.
  pause
)
