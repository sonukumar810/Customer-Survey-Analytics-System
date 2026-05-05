@echo off
title Customer Purchase Survey — ELT Pipeline
color 0A
echo.
echo  =====================================================
echo   Customer Purchase Survey Analytics - ELT Pipeline
echo  =====================================================
echo.

:: Move to project root (one level up from elt/)
cd /d "%~dp0.."

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  ERROR: Python not found. Install from python.org
    pause
    exit /b 1
)

:: Install dependencies
echo  Installing / verifying Python dependencies...
pip install -r elt\requirements.txt -q

echo.
echo  Running ELT pipeline...
echo  -------------------------------------------------------
python elt\pipeline.py %*

echo.
echo  -------------------------------------------------------
echo  Done! Check data\ folder for Excel outputs.
echo  -------------------------------------------------------
echo.
pause
