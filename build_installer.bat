@echo off
setlocal
cd /d "%~dp0"

if not exist dist\EpisodePickr.exe (
    echo ERROR: dist\EpisodePickr.exe was not found.
    echo Run build_windows.bat first, then run this script again.
    goto :failed
)

set "ISCC="
for %%P in ("%ProgramFiles%\Inno Setup 6\ISCC.exe" "%ProgramFiles%\Inno Setup 7\ISCC.exe" "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" "%ProgramFiles(x86)%\Inno Setup 7\ISCC.exe" "%LocalAppData%\Programs\Inno Setup 6\ISCC.exe" "%LocalAppData%\Programs\Inno Setup 7\ISCC.exe") do (
    if exist "%%~P" set "ISCC=%%~P"
)

if not defined ISCC for /d %%D in ("%ProgramFiles%\Inno Setup *" "%ProgramFiles(x86)%\Inno Setup *" "%LocalAppData%\Programs\Inno Setup *") do (
    if exist "%%~D\ISCC.exe" set "ISCC=%%~D\ISCC.exe"
)

if not defined ISCC (
    for /f "delims=" %%P in ('where ISCC.exe 2^>nul') do if not defined ISCC set "ISCC=%%P"
)

if not defined ISCC (
    echo ERROR: Inno Setup was not found.
    echo Install it from https://jrsoftware.org/isinfo.php and run this script again.
    goto :failed
)

echo Using Inno Setup: "%ISCC%"
"%ISCC%" EpisodePickr.iss
if errorlevel 1 (
    echo ERROR: Inno Setup could not compile EpisodePickr.iss.
    goto :failed
)

if not exist installer\EpisodePickr-Setup.exe (
    echo ERROR: The compiler finished but no installer was created.
    goto :failed
)

echo.
echo Installer complete: installer\EpisodePickr-Setup.exe
pause
exit /b 0

:failed
echo.
pause
exit /b 1
