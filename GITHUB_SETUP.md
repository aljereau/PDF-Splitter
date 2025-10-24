# GitHub Actions Setup Guide

## Step 1: Create GitHub Repository

1. **Go to GitHub.com** and sign in
2. **Click "New repository"** (green button)
3. **Repository name**: `pdf-splitter-app`
4. **Description**: `Easy PDF splitting application for RyanRent & Co`
5. **Make it Private** (since it's for internal use)
6. **Don't initialize** with README (we already have files)
7. **Click "Create repository"**

## Step 2: Push Your Code to GitHub

Run these commands in your terminal:

```bash
# Add GitHub as remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/pdf-splitter-app.git

# Push your code to GitHub
git branch -M main
git push -u origin main
```

## Step 3: GitHub Actions Will Automatically Build

Once you push the code, GitHub Actions will:
1. **Automatically detect** the workflow file
2. **Build Windows executable** (.exe)
3. **Build Mac application** (.app)
4. **Create downloadable artifacts**

## Step 4: Download Executables

1. **Go to your repository** on GitHub
2. **Click "Actions" tab**
3. **Click on the latest workflow run**
4. **Scroll down to "Artifacts"**
5. **Download**:
   - `PDF_Splitter_Windows` (contains .exe file)
   - `PDF_Splitter_Mac` (contains .app file)

## Step 5: Share with Colleagues

1. **Extract the Windows .exe** from the downloaded artifact
2. **Send the .exe file** to your Windows colleagues
3. **They just double-click it** - no installation needed!

## Benefits of GitHub Actions

- ✅ **Automatic builds** - no manual work needed
- ✅ **Always up-to-date** - builds latest code
- ✅ **Professional executables** - properly packaged
- ✅ **Easy sharing** - download and distribute
- ✅ **Version control** - track changes over time
- ✅ **Free** - GitHub Actions is free for private repos

## Troubleshooting

**GitHub Actions not running**:
- Check if the workflow file is in `.github/workflows/`
- Make sure the file is named `build.yml`
- Push the code to trigger the workflow

**Build fails**:
- Check the Actions tab for error messages
- Make sure all required files are committed
- Verify the Python dependencies are correct

**Can't find artifacts**:
- Wait for the build to complete (green checkmark)
- Look in the "Artifacts" section at the bottom
- Download and extract the zip files

## Next Steps

1. **Create the GitHub repository**
2. **Push your code**
3. **Download the Windows .exe**
4. **Share with colleagues**
5. **Enjoy easy PDF splitting!**

Your colleagues will love how simple it is - just download and double-click!
