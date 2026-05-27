@echo off
setlocal

where py >nul 2>nul
if %errorlevel%==0 (
  py -3 "%~dp0fractional_visualizer.py"
  exit /b %errorlevel%
)

where python >nul 2>nul
if %errorlevel%==0 (
  python "%~dp0fractional_visualizer.py"
  exit /b %errorlevel%
)

echo Python 3.10 or newer is required to run Fractional Visualizer.
echo Install Python from https://www.python.org/downloads/ and try again.
pause
exit /b 1
