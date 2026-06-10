@echo off
chcp 65001 >nul
title Rick Sanchez Chatbot - GUI
cls
echo.
echo  Launching Rick Sanchez Chatbot GUI...
echo.

cd /d "d:\VSCODE\FINAL YEAR PROJECT\desktop apps\uni chatbot"
python rick_gui.py

if %ERRORLEVEL% neq 0 (
    echo.
    echo  ERROR: Could not launch GUI.
    echo  Try the terminal version instead: run_terminal.bat
    pause
)
