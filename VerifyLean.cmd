@echo off
cd /d "%~dp0"
if exist ".verify-cache\.lake\packages\mathlib" (
    call Verify.cmd --lean
) else (
    call Verify.cmd --setup
)
exit /b %errorlevel%
