@echo off
echo PDF Splitter - Python Installation Helper
echo =========================================
echo.

echo This script will help you install Python and build the PDF Splitter.
echo.

echo Step 1: Checking if Python is installed...
python --version >nul 2>&1
if not errorlevel 1 (
    echo Python is already installed!
    python --version
    goto :build
)

echo Python is not installed. Let's install it...
echo.
echo Please follow these steps:
echo.
echo 1. Go to https://www.python.org/downloads/
echo 2. Click "Download Python" (latest version)
echo 3. Run the downloaded installer
echo 4. IMPORTANT: Check "Add Python to PATH" during installation
echo 5. Click "Install Now"
echo 6. Restart your computer after installation
echo.
echo After installing Python, run this script again.
echo.
pause
exit /b 0

:build
echo.
echo Step 2: Installing PDF Splitter dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again.
    pause
    exit /b 1
)

echo.
echo Step 3: Building PDF Splitter executable...
pyinstaller --onefile --windowed --name "PDF_Splitter" --distpath "dist" --workpath "build" --specpath "build" main.py
if errorlevel 1 (
    echo ERROR: Failed to build executable
    pause
    exit /b 1
)

echo.
echo SUCCESS! PDF Splitter is ready!
echo.
echo The executable is located at: dist\PDF_Splitter.exe
echo You can now use this .exe file on any Windows computer.
echo.
echo To use PDF Splitter:
echo 1. Double-click PDF_Splitter.exe
echo 2. Select your PDF file
echo 3. Choose how to split it
echo 4. Click Split PDF
echo.
pause
