@echo off
setlocal EnableExtensions
title Agency OS A-to-Z Complete System Installer (19 Plugins + All Studios)

echo ============================================================================
echo   FACELESS ^& SLOW ENGLISH AGENCY OS — 1-CLICK A-TO-Z MASTER INSTALLER
echo   Installs ALL 19 Plugins + Niche Factory v9.0 + Video Editor v10.1
echo   + Visual DNA Forge (13 Styles) + Slow English Breakdown Core
echo ============================================================================
echo.

where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python 3.11+ was not found in PATH!
    echo Please install Python 3.11+ from https://www.python.org/downloads/
    echo ^(Make sure to check "Add Python to PATH" during installation^).
    pause
    exit /b 1
)

python "%~dp0install_all_agency_os.py" %*
set EXIT_CODE=%ERRORLEVEL%

echo.
if %EXIT_CODE% EQU 0 (
    echo [SUCCESS] A-to-Z Agency OS installation check completed cleanly!
) else (
    echo [ERROR] Installer exited with code %EXIT_CODE%. Review output above.
)

if "%~1"=="" pause
exit /b %EXIT_CODE%
