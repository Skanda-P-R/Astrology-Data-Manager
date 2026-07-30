@echo off
title Launching Astrology Data Manager...
start "" pythonw "%~dp0app.py"
if errorlevel 1 (
    start "" python "%~dp0app.py"
)
exit
