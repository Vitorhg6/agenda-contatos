@echo off
rem Dois cliques neste arquivo preparam e iniciam a aplicacao.
cd /d "%~dp0"
echo Iniciando a Agenda de Contatos. Aguarde, isso pode levar cerca de 1 minuto na primeira vez...
where py >nul 2>nul
if %errorlevel%==0 (py -3 iniciar.py) else (python iniciar.py)
if errorlevel 1 (
    echo.
    echo Nao foi possivel iniciar. Verifique se o Python 3.12 ou superior esta instalado.
    pause
)
