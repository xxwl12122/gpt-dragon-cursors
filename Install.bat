@echo off
setlocal
chcp 65001 >nul
title GPT Dragon Cursors - Installer
set "SCRIPT_DIR=%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%SCRIPT_DIR%Install_GPT_Cursors.ps1"
echo.
pause
