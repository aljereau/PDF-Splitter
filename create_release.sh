#!/bin/bash
# Simple script to create a new release

# Get version number from user or use default
if [ -z "$1" ]; then
    VERSION="v1.0.0"
    echo "No version specified, using default: $VERSION"
    echo "Usage: ./create_release.sh v1.0.1"
else
    VERSION="$1"
fi

# Create and push the tag
echo "Creating release $VERSION..."
git tag -a "$VERSION" -m "Release $VERSION"
git push origin "$VERSION"

echo ""
echo "✅ Release tag created and pushed!"
echo "🚀 GitHub Actions will now build the executables and create the release."
echo "📦 Check https://github.com/aljereau/PDF-Splitter/releases in a few minutes."
echo ""
echo "Your colleagues can download from there without needing a GitHub account!"

