@echo off
rem Double-clic : envoie cette version de Trace sur GitHub, avec le git de ce PC.
rem Rien n'est installe et les reglages git du PC ne changent pas.
chcp 65001 >nul
title Trace : envoi sur GitHub
set "TRACE_DIR=%~dp0"
if not exist "%~dp0publier.sh" (
  echo Decompresse d'abord le fichier zip : clic droit, Extraire tout. Puis relance PUBLIER.bat.
  goto fin
)
where git >nul 2>nul
if errorlevel 1 (
  echo Git n'est pas installe sur ce PC, ou Windows ne le trouve pas : https://git-scm.com/download/win
  goto fin
)
cd /d "%TEMP%"
git -c "alias.trace=!. \"$TRACE_DIR/publier.sh\"" trace
:fin
echo.
pause
