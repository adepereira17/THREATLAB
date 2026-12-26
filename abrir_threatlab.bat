
@echo off
setlocal

cd /d "%~dp0"

if "%~1"=="" (
    echo THREATLAB - Nenhum arquivo informado.
    exit /b 1
)

python -m ransomware.src.main "%~1"

endlocal
