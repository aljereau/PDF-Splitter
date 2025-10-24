# PDF Splitter - English Version

A simple desktop application to split PDF files into different parts.

## Features

- **Split all pages**: Each page becomes a separate PDF file
- **Split in half**: PDF is divided into two equal parts
- **Split from specific page**: Split from a certain page (before/after)
- **Custom page ranges**: Specify exact page ranges (e.g., 1-5, 6-10, 11-end)

## Installation

### For Windows users:
1. Download `PDF_Splitter.exe` from the `dist` folder
2. Double-click the file to start the application
3. No additional installation required!

### For Mac users:
1. Download `PDF_Splitter.app` from the `dist` folder
2. Double-click the application to start it
3. You may need to approve the application first in System Preferences > Security & Privacy

## Usage

1. **Select PDF file**:
   - Click "Browse PDF File" to select a file
   - Or drag and drop a PDF file directly into the window

2. **Choose split option**:
   - Select one of the four split options
   - Fill in additional information if needed (page numbers, ranges)

3. **Select output directory**:
   - Choose where the split files should be saved
   - Default is the same folder as the original file

4. **Split PDF**:
   - Click "Split PDF" to start the process
   - Wait for the process to complete
   - Click "Open Output Folder" to view the results

## Split Options Explained

### Split all pages
Each page becomes a separate PDF file named `original_page_X.pdf`

### Split in half
The PDF is divided into two equal parts:
- `original_part1.pdf` (first half)
- `original_part2.pdf` (second half)

### Split from specific page
Choose a page where you want to split:
- **Before this page**: Pages 1 to (selected page - 1) and pages (selected page) to end
- **After this page**: Pages 1 to (selected page) and pages (selected page + 1) to end

### Custom page ranges
Specify exact ranges separated by commas:
- `1-5,6-10,11-end` - Pages 1-5, 6-10, and 11 to end
- `1,3,5-7` - Page 1, page 3, and pages 5-7
- `1-3,4-6` - Pages 1-3 and 4-6

## Technical Details

- **Platform**: Cross-platform (Windows and Mac)
- **Language**: Python with PyQt6 GUI
- **PDF library**: pypdf
- **Build tool**: PyInstaller for standalone executables

## Troubleshooting

### Mac: "App can't be opened because the developer cannot be verified"
1. Go to System Preferences > Security & Privacy
2. Click "Open Anyway" next to the PDF_Splitter warning
3. Or right-click the app and select "Open"

### Windows: Antivirus warning
This can happen because it's a new executable. Add the folder to your antivirus software's exceptions.

### PDF cannot be loaded
- Check if the file is a valid PDF
- Make sure the file is not corrupted
- Try opening the PDF in another PDF viewer

## Development

For developers who want to modify the source code:

```bash
# Install dependencies
pip install -r requirements.txt

# Start application
python main.py

# Build Windows executable
build_windows.bat

# Build Mac application
./build_mac.sh
```

## License

This application is created for internal use at RyanRent & Co.
