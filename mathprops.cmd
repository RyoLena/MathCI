@echo off
setlocal
set PYTHONUTF8=1
if not exist "%~dp0.venv\Scripts\python.exe" (
  echo See README.md for setup.
  exit /b 2
)
"%~dp0.venv\Scripts\python.exe" "%~dp0mathprops.py" %*
exit /b %errorlevel%
