# PDF Splitter

A simple desktop application to split PDF files into different parts.

[![Build Status](https://github.com/aljereau/PDF-Splitter/actions/workflows/build.yml/badge.svg)](https://github.com/aljereau/PDF-Splitter/actions)

## ✨ Features

- **Split all pages** - Each page becomes a separate PDF file
- **Split in half** - PDF is divided into two equal parts
- **Split from specific page** - Split from a certain page (before/after)
- **Custom page ranges** - Specify exact page ranges (e.g., 1-5, 6-10, 11-end)

## 🚀 Usage for End Users (Non-Technical)

### Windows Users:
1. **Download** the latest `PDF_Splitter.exe` file from [GitHub Releases](https://github.com/aljereau/PDF-Splitter/releases/latest) ⬅️ **No GitHub account needed!**
2. **Double-click** the file to start the application
3. **Select** your PDF and choose a split option
4. **Done!** - No installation or Python required

### Mac Users:
1. **Download** the latest `PDF_Splitter.app.zip` from [GitHub Releases](https://github.com/aljereau/PDF-Splitter/releases/latest) ⬅️ **No GitHub account needed!**
2. **Extract the zip file**
3. **Remove the quarantine flag** (important!):
   ```bash
   xattr -cr PDF_Splitter.app
   ```
4. **Double-click** the application to start it

**Note:** If you get the message "PDF_Splitter is damaged", see [Mac Setup Guide](MAC_SETUP.md) for solutions.

## 📖 How to Use

1. **Select PDF file** - Click "Browse PDF File" or drag a PDF into the window
2. **Choose split option** - Select how you want to split the PDF
3. **Select output directory** - Choose where the split files should be saved
4. **Split PDF** - Click "Split PDF" and wait for the process to complete

## 🛠️ For Developers

### Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Start application
python main.py
```

### Local Build

**Mac:**
```bash
pyinstaller --onedir --windowed --name "PDF_Splitter" main.py
```

**Windows:**
```bash
pyinstaller --onefile --windowed --name "PDF_Splitter" main.py
```

### Automated Builds

This project uses GitHub Actions to automatically build Windows and Mac executables on every push to the `main` branch.

## 📁 Project Structure

```
PDF-Splitter/
├── .github/workflows/
│   └── build.yml          # GitHub Actions workflow
├── main.py                # GUI application
├── pdf_splitter.py        # PDF splitting logic
├── requirements.txt       # Python dependencies
└── README.md              # This file
```

## 🔧 Technical Details

- **Platform**: Cross-platform (Windows and Mac)
- **Framework**: PyQt6 for GUI
- **PDF Library**: pypdf for PDF manipulation
- **Build Tool**: PyInstaller for standalone executables

## 📝 License

This application is created for internal use at RyanRent & Co.

---

[Dutch Version](README.md)
