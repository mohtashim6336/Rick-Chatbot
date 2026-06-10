@echo off
chcp 65001 >nul
title Rick Sanchez Chatbot — Setup
echo.
echo  ===================================================
echo   Rick Sanchez Chatbot — First-Time Setup
echo  ===================================================
echo.
echo  You will need a FREE Groq API key.
echo  Get one at: https://console.groq.com
echo.

set PYTHON_EXE="d:\VSCODE\FINAL YEAR PROJECT\desktop practice\gemini\Scripts\python.exe"

%PYTHON_EXE% "d:\VSCODE\FINAL YEAR PROJECT\desktop apps\uni chatbot\setup.py"

echo.
pause
