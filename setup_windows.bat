@echo off
echo Checking your magic computer for Python...
python --version >nul 2>&1
if errorlevel 1 (
  echo.
  echo *** Python not found! ***
  echo.
  echo Please install Python so the magic can work:
  echo 1. Open the Microsoft Store (search for it in Windows search bar)
  echo 2. Search for "Python 3.12" or "Python"
  echo 3. Click "Get" or "Install" on the one by "Python Software Foundation"
  echo 4. Wait for it to install (about 1-2 minutes)
  echo 5. Come back here and double-click START_HERE.bat again
  echo.
  echo If Microsoft Store not available, go to python.org/downloads and install Python 3.12
  echo Make sure to check "Add Python to PATH" during install!
  echo.
  pause
  exit /b 1
)
echo Python found! Great.
echo Creating magic folders...
if not exist "MyTreasures" mkdir "MyTreasures"
if not exist "app" mkdir "app"
echo.
echo All set! Your wizard is ready.
exit /b 0
