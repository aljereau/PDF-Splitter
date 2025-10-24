# PDF Splitter - Mac Setup Guide

## Issue: "PDF_Splitter is damaged and can't be opened"

This is a common macOS security warning for apps downloaded from the internet that aren't signed with an Apple Developer ID certificate.

## Solution 1: Remove Quarantine Attribute (Recommended)

1. **Open Terminal** (Applications > Utilities > Terminal)
2. **Navigate to where you downloaded the app**:
   ```bash
   cd ~/Downloads
   ```
3. **Remove the quarantine attribute**:
   ```bash
   xattr -cr PDF_Splitter.app
   ```
4. **Double-click the app** - it should now open!

## Solution 2: Right-Click Method

1. **Right-click** (or Control+click) on `PDF_Splitter.app`
2. **Select "Open"** from the menu
3. **Click "Open"** in the security dialog
4. The app will now open

## Solution 3: System Preferences Method

1. **Try to open the app** (double-click)
2. **Go to System Preferences** > Security & Privacy
3. **Click "Open Anyway"** next to the PDF_Splitter warning
4. **Confirm** by clicking "Open"

## Solution 4: Remove and Re-download

If none of the above work:

1. **Delete the damaged app**
2. **Clear your download cache**
3. **Re-download** from GitHub Actions
4. **Try Solution 1** again

## For Future Downloads

After downloading the app from GitHub Actions, always run:
```bash
xattr -cr PDF_Splitter.app
```

This removes the quarantine flag that macOS adds to files downloaded from the internet.

## Why This Happens

- GitHub Actions builds aren't signed with an Apple Developer ID certificate
- macOS Gatekeeper blocks unsigned apps by default
- The quarantine attribute tells macOS the app came from the internet
- Removing the quarantine attribute or using "Open Anyway" allows the app to run

## Alternative: Run from Source

If you prefer not to deal with security warnings, you can run the app directly from source:

```bash
# Install dependencies
pip3 install -r requirements.txt

# Run the app
python3 main.py
```

This runs the Python source code directly without needing a packaged .app file.

