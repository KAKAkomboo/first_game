@echo off
rem Runs lint + smoke tests. Exit code 0 = all good.
setlocal
set "RENPY=B:\Program\renpy\renpy-8.6.2-sdk\renpy.exe"
if not exist "%RENPY%" (
    echo Ren'Py not found at:
    echo %RENPY%
    pause
    exit /b 1
)

echo === lint ===
"%RENPY%" "%~dp0." lint
if errorlevel 1 goto fail

echo === tests ===
"%RENPY%" "%~dp0." test m0
if errorlevel 1 goto fail

echo.
echo All checks passed.
pause
exit /b 0

:fail
echo.
echo Check failed. See messages above.
pause
exit /b 1
