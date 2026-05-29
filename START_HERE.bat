@echo off
title Magic Income Wizard Launcher
echo.
echo ✨✨✨ WELCOME YOUNG WIZARD! ✨✨✨
echo.
echo This will set up the magic app for you.
echo.
call setup_windows.bat
if errorlevel 1 (
  echo.
  echo Setup had a problem. Please read TROUBLESHOOTING.md or ask a grown-up.
  pause
  exit /b 1
)
echo.
echo Setup complete! Launching the Magic App now...
echo A beautiful window should open. If not, read TROUBLESHOOTING.md
echo.
call launch_app.bat
