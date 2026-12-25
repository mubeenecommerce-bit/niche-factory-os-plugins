@echo off
setlocal EnableExtensions
title Niche Factory OS — Team 1-Click Setup & Auto-Sync

echo ============================================================================
echo   NICHE FACTORY OS — 1-CLICK TEAM SETUP (ZERO GITHUB LOGIN REQUIRED)
echo ============================================================================
echo.

if exist "D:\" (
    set "TARGET_ROOT=D:\Niche_Factory_Studio"
) else (
    set "TARGET_ROOT=%USERPROFILE%\Niche_Factory_Studio"
)
set "PLUGIN_DST=%USERPROFILE%\.gemini\config\plugins"
set "REPO_DIR=%~dp0"

if not exist "%TARGET_ROOT%" mkdir "%TARGET_ROOT%"
if not exist "%TARGET_ROOT%\scripts" mkdir "%TARGET_ROOT%\scripts"
if not exist "%TARGET_ROOT%\niches\_TEMPLATE" mkdir "%TARGET_ROOT%\niches\_TEMPLATE"
if not exist "%PLUGIN_DST%" mkdir "%PLUGIN_DST%"

echo [1/4] Installing core docs and templates into %TARGET_ROOT% ...
if exist "%REPO_DIR%core\WORKFLOW_ARCHITECT.md" copy /Y "%REPO_DIR%core\WORKFLOW_ARCHITECT.md" "%TARGET_ROOT%\" >nul
if exist "%REPO_DIR%core\MASTER_PROMPTING_BIBLE.md" copy /Y "%REPO_DIR%core\MASTER_PROMPTING_BIBLE.md" "%TARGET_ROOT%\" >nul
if exist "%REPO_DIR%core\_TEMPLATE" xcopy /E /I /Y "%REPO_DIR%core\_TEMPLATE" "%TARGET_ROOT%\niches\_TEMPLATE" >nul

echo [2/4] Installing Python scripts into %TARGET_ROOT%\scripts ...
if exist "%REPO_DIR%scripts" xcopy /E /I /Y "%REPO_DIR%scripts" "%TARGET_ROOT%\scripts" >nul

echo [3/4] Installing plugins into %PLUGIN_DST% ...
if exist "%REPO_DIR%plugins" xcopy /E /I /Y "%REPO_DIR%plugins" "%PLUGIN_DST%" >nul

echo [4/4] Saving installed version metadata and Public GitHub sync config ...
if exist "%REPO_DIR%version.json" copy /Y "%REPO_DIR%version.json" "%TARGET_ROOT%\version.json" >nul
if not exist "%TARGET_ROOT%\config" mkdir "%TARGET_ROOT%\config"
if not exist "%TARGET_ROOT%\config\sync_config.json" (
    > "%TARGET_ROOT%\config\sync_config.json" (
        echo {
        echo   "repo_name": "niche-factory-os-plugins",
        echo   "visibility": "public",
        echo   "repo_url": "https://github.com/mubeenecommerce-bit/niche-factory-os-plugins",
        echo   "raw_version_url": "https://raw.githubusercontent.com/mubeenecommerce-bit/niche-factory-os-plugins/main/version.json",
        echo   "repo_zip_url": "https://github.com/mubeenecommerce-bit/niche-factory-os-plugins/archive/refs/heads/main.zip"
        echo }
    )
)

echo.
echo [OPTIONAL] Adding Windows Login Auto-Sync check (runs auto_sync.py --pull)...
set "AUTO_CMD=python \"%TARGET_ROOT%\scripts\auto_sync.py\" --pull"
schtasks /Create /TN "NicheFactoryAutoSync" /TR "%AUTO_CMD%" /SC ONLOGON /F >nul 2>&1
if %ERRORLEVEL%==0 (
    echo   OK: Scheduled task 'NicheFactoryAutoSync' created (runs at Windows logon).
) else (
    echo   NOTE: Could not register Scheduled Task (run as Admin if needed). Manual: python D:\Niche_Factory_Studio\scripts\auto_sync.py --pull
)

echo.
echo ============================================================================
echo   SETUP COMPLETE! Plugins & core files are installed.
echo   Manual Update Check: python D:\Niche_Factory_Studio\scripts\auto_sync.py --pull
echo ============================================================================
pause
