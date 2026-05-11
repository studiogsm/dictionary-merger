@echo off
REM ============================================================
REM  Dictionary Merger - build script
REM  Version: 1.0.0
REM  Author : Krystian Zarzecki / Laboratorium Elektroniki
REM  Web    : https://laboratorium-elektroniki.pl
REM ============================================================

setlocal

echo.
echo ============================================================
echo  Dictionary Merger v1.0.0 - build to standalone EXE
echo  (c) 2025 Krystian Zarzecki / Laboratorium Elektroniki
echo ============================================================
echo.

where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python not found in PATH.
    echo Install Python 3.10+ from https://www.python.org with "Add Python to PATH".
    pause
    exit /b 1
)

echo [1/3] Installing dependencies...
python -m pip install --upgrade pip
python -m pip install tkinterdnd2 pyinstaller
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo [2/3] Building EXE (one file, windowed)...
pyinstaller --onefile --windowed --name "DictionaryMerger_v1_0_0" --collect-all tkinterdnd2 dictionary_merger_v1_0_0.py
if errorlevel 1 (
    echo [ERROR] PyInstaller failed.
    pause
    exit /b 1
)

echo.
echo [3/3] Done.
echo.
echo Output: dist\DictionaryMerger_v1_0_0.exe
echo.
pause
endlocal
