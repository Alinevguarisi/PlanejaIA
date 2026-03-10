@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo.
echo ===== PlanejaIA - Iniciando o servidor =====
echo.

if not exist ".venv\Scripts\activate.bat" (
    echo [ERRO] Ambiente virtual nao encontrado. Crie com:
    echo   python -m venv .venv
    echo   .venv\Scripts\activate
    echo   pip install -r requirements.txt
    pause
    exit /b 1
)

call .venv\Scripts\activate.bat

echo Diretorio: %CD%
echo.
echo Subindo o servidor... Acesse: http://127.0.0.1:8000/docs
echo Para parar: feche esta janela ou pressione CTRL+C
echo.

python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

pause
