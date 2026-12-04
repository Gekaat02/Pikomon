@echo off
setlocal
chcp 65001 >nul
set "PYTHONUTF8=1"
title Pikomon - jogo de terminal

rem The ZIP contains this script inside the Pikomon project folder.
cd /d "%~dp0.."
if errorlevel 1 goto pasta_invalida

where py >nul 2>&1
if not errorlevel 1 goto usar_launcher

where python >nul 2>&1
if errorlevel 1 goto sem_python
goto usar_python

:usar_launcher
py -3 -c "import keyboard" >nul 2>&1
if errorlevel 1 goto dependencia_launcher
py -3 -X utf8 -m Pikomon.Backend.Main %*
set "GAME_EXIT=%ERRORLEVEL%"
goto finalizar

:usar_python
python -c "import keyboard" >nul 2>&1
if errorlevel 1 goto dependencia_python
python -X utf8 -m Pikomon.Backend.Main %*
set "GAME_EXIT=%ERRORLEVEL%"
goto finalizar

:dependencia_launcher
echo A dependencia Python "keyboard" nao esta instalada.
echo Instale com: py -3 -m pip install keyboard
set "GAME_EXIT=1"
goto finalizar

:dependencia_python
echo A dependencia Python "keyboard" nao esta instalada.
echo Instale com: python -m pip install keyboard
set "GAME_EXIT=1"
goto finalizar

:sem_python
echo Python 3 nao foi encontrado. Instale Python 3 e tente novamente.
set "GAME_EXIT=9009"
goto finalizar

:pasta_invalida
echo Nao foi possivel acessar a pasta do jogo.
set "GAME_EXIT=1"

:finalizar
echo.
if not "%GAME_EXIT%"=="0" echo O jogo terminou com erro %GAME_EXIT%.
pause
exit /b %GAME_EXIT%
