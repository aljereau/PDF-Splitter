# PDF Splitter - Windows Installation Guide

## The Problem
Your colleague's Windows computer doesn't have Python installed, so the build script can't run.

## The Solution

### Method 1: Complete Installation Script (Recommended)
I've created `install_and_build.bat` which will:
1. Check if Python is installed
2. Guide your colleague through Python installation if needed
3. Install all dependencies
4. Build the executable
5. Provide clear success instructions

**Instructions for your colleague:**
1. Copy the entire PDF Splitter folder to their computer
2. Double-click `install_and_build.bat`
3. Follow the on-screen instructions
4. Wait for the build to complete
5. Use `PDF_Splitter.exe` from the `dist` folder

### Method 2: Manual Installation
If the script doesn't work, your colleague can:

1. **Install Python manually**:
   - Go to https://www.python.org/downloads/
   - Download Python for Windows
   - **CRITICAL**: Check "Add Python to PATH" during installation
   - Restart computer after installation

2. **Build the executable**:
   - Open Command Prompt (cmd)
   - Navigate to the PDF Splitter folder
   - Run: `pip install -r requirements.txt`
   - Run: `pyinstaller --onefile --windowed --name "PDF_Splitter" main.py`

### Method 3: Pre-built Executable
If you have access to a Windows computer with Python:
1. Install Python on that Windows machine
2. Copy the PDF Splitter files
3. Run `build_windows.bat`
4. Send the `PDF_Splitter.exe` to your colleague

## Files Your Colleague Needs
Make sure they have all these files:
- `main.py`
- `pdf_splitter.py`
- `requirements.txt`
- `install_and_build.bat` (new helper script)
- `build_windows.bat` (original build script)
- `README.md` (instructions)

## Troubleshooting

**"Python is not recognized"**:
- Python not installed or not in PATH
- Solution: Reinstall Python and check "Add Python to PATH"

**"pip is not recognized"**:
- Python installation incomplete
- Solution: Reinstall Python from python.org

**Build fails**:
- Check internet connection
- Make sure all files are present
- Try running Command Prompt as Administrator

**Executable won't run**:
- Antivirus might be blocking it
- Add the folder to antivirus exceptions
- Try running as Administrator

## Quick Start for Your Colleague
1. Double-click `install_and_build.bat`
2. Follow the instructions
3. Wait for completion
4. Use `PDF_Splitter.exe` from `dist` folder
5. Done!

The executable will work on any Windows computer without needing Python installed.
