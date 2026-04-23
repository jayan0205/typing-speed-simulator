@echo off
REM Build configuration for Windows batch script
REM Run this to build the .exe: build.bat
echo Building TypingSimulator.exe...
echo.

REM Check if PyInstaller is installed
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    python -m pip install pyinstaller
)

REM Build the executable
echo Building executable...
pyinstaller --onefile --windowed --name "TypingSimulator" typing_simulator.py

echo.
echo Build complete! 
echo The executable is located in: dist\TypingSimulator.exe
pause
