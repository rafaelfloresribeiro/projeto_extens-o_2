@echo off
setlocal enabledelayedexpansion

set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

if not exist "venv" (
    echo Configurando ambiente pela primeira vez...
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
    echo Ambiente pronto!
) else (
    call venv\Scripts\activate.bat
)

cd src
python main.py
pause
