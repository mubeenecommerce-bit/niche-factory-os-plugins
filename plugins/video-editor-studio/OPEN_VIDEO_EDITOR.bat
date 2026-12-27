@echo off
cd /d "%~dp0"
set "PY_EXE="
for /f "delims=" %%P in ('where pythonw 2^>nul') do if not defined PY_EXE if exist "%%~P" set "PY_EXE=%%~P"
if not defined PY_EXE for /f "delims=" %%P in ('python -c "import sys; print(sys.executable)" 2^>nul') do if exist "%%~P" set "PY_EXE=%%~P"
if not defined PY_EXE (
    echo [ERROR] Python nahi mila! Pehle INSTALL_SYSTEM.bat chalayein.
    pause
    exit /b 1
)
start "" "%PY_EXE%" "%~dp0studio_gui.py"
