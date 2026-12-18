@echo off
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
where py.exe >nul 2>nul
if errorlevel 1 goto python
py -3 -B verify.py %*
goto done
:python
python -B verify.py %*
:done
set "rc=%errorlevel%"
if not "%rc%"=="0" echo Verification failed. See output above.
if "%rc%"=="0" echo Requested checks completed.
if not defined CI pause
exit /b %rc%
