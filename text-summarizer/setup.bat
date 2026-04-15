@echo off
REM Quick Start Script for Text Summarizer
REM This script automates the setup process

echo.
echo ============================================================
echo         AI Text Summarizer - Quick Start Setup
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [✓] Python detected
python --version
echo.

REM Create virtual environment
echo [*] Creating virtual environment...
python -m venv venv

echo [✓] Virtual environment created
echo.

REM Activate virtual environment
echo [*] Activating virtual environment...
call venv\Scripts\activate.bat

echo [✓] Virtual environment activated
echo.

REM Install requirements
echo [*] Installing required packages...
echo This may take 5-10 minutes on first run...
echo.

pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo [ERROR] Failed to install packages
    pause
    exit /b 1
)

echo.
echo [✓] All packages installed successfully!
echo.
echo ============================================================
echo              Setup Complete!
echo ============================================================
echo.
echo To run the Text Summarizer, execute:
echo     python summarizer.py
echo.
echo The virtual environment will stay activated.
echo.
pause
