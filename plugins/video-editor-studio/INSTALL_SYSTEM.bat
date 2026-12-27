@echo off
cd /d "%~dp0"
echo ====================================================================
echo   VIDEO EDITOR STUDIO v1.0 - PORTABLE AUTO-INSTALLER FOR ANTIGRAVITY
echo ====================================================================
set "PY_EXE="
for /f "delims=" %%P in ('where python 2^>nul') do if not defined PY_EXE if exist "%%~P" set "PY_EXE=%%~P"
if not defined PY_EXE (
    echo [ERROR] Python 3.10+ nahi mila. Microsoft Store / python.org se Python install karein.
    pause
    exit /b 1
)
echo [1/5] Installing required Python libraries (core + yt-dlp + google-genai)...
"%PY_EXE%" -m pip install --upgrade -r requirements.txt

echo [2/5] Checking FFmpeg availability...
where ffmpeg >nul 2>nul
if errorlevel 1 (
    if not exist "%~dp0bin\ffmpeg.exe" (
        echo [INFO] FFmpeg PATH par nahi mila - winget se Gyan.FFmpeg install karne ki koshish ho rahi hai...
        where winget >nul 2>nul && winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
    )
)

echo [3/5] Checking Node.js availability (for yt-dlp YouTube JS runtime)...
where node >nul 2>nul
if errorlevel 1 (
    echo [INFO] Node.js PATH par nahi mila - winget se OpenJS.NodeJS.LTS install karne ki koshish ho rahi hai...
    where winget >nul 2>nul && winget install -e --id OpenJS.NodeJS.LTS --accept-package-agreements --accept-source-agreements
)

echo [4/5] Syncing Video Editor Studio plugin globally into Antigravity...
"%PY_EXE%" install_to_antigravity.py

echo [5/5] Setup complete! Launching Video Editor Studio Desktop GUI...
start "" "%PY_EXE%" "%~dp0studio_gui.py"
pause
