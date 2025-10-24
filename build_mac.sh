#!/bin/bash
echo "Building PDF Splitter for Mac..."
echo

# Create build directory
mkdir -p build
mkdir -p dist

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

# Build executable
echo "Building Mac application..."
pyinstaller --onefile --windowed --name "PDF_Splitter" --distpath "dist" --workpath "build" --specpath "build" main.py

echo
echo "Build complete! Application created in dist/PDF_Splitter.app"
echo
