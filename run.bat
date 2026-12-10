@echo off
rem Double-click to play. You can also drag this file arguments: run.bat lint
setlocal
set "RENPY=B:\Program\renpy\renpy-8.6.2-sdk\renpy.exe"
if not exist "%RENPY%" (
    echo Ren'Py not found at:
    echo %RENPY%
    echo Install the Ren'Py SDK or edit the RENPY path in this file.
    pause
    exit /b 1
)
"%RENPY%" "%~dp0." %*
