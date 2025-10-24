# PDF Splitter

Een eenvoudige desktop applicatie om PDF-bestanden te splitsen in verschillende delen.

[![Build Status](https://github.com/aljereau/PDF-Splitter/actions/workflows/build.yml/badge.svg)](https://github.com/aljereau/PDF-Splitter/actions)

## ✨ Functies

- **Alle pagina's splitsen** - Elke pagina wordt een apart PDF-bestand
- **In tweeën splitsen** - PDF wordt verdeeld in twee gelijke delen
- **Van specifieke pagina splitsen** - Splits vanaf een bepaalde pagina (voor/na)
- **Aangepaste paginareeksen** - Specificeer exacte paginareeksen (bijv. 1-5, 6-10, 11-end)

## 🚀 Gebruik voor Eindgebruikers (Niet-Technisch)

### Windows Gebruikers:
1. **Download** het nieuwste `PDF_Splitter.exe` bestand van [GitHub Releases](https://github.com/aljereau/PDF-Splitter/releases/latest) ⬅️ **Geen GitHub account nodig!**
2. **Dubbelklik** op het bestand om de applicatie te starten
3. **Selecteer** je PDF en kies een splitsoptie
4. **Klaar!** - Geen installatie of Python vereist

### Mac Gebruikers:
1. **Download** de nieuwste `PDF_Splitter.app.zip` van [GitHub Releases](https://github.com/aljereau/PDF-Splitter/releases/latest) ⬅️ **Geen GitHub account nodig!**
2. **Pak het zip-bestand uit**
3. **Verwijder de quarantine flag** (belangrijk!):
   ```bash
   xattr -cr PDF_Splitter.app
   ```
4. **Dubbelklik** op de applicatie om deze te starten

**Let op:** Als je de melding "PDF_Splitter is beschadigd" krijgt, zie [Mac Setup Guide](MAC_SETUP.md) voor oplossingen.

## 📖 Hoe te Gebruiken

1. **PDF-bestand selecteren** - Klik op "Browse PDF File" of sleep een PDF in het venster
2. **Splitsoptie kiezen** - Selecteer hoe je de PDF wilt splitsen
3. **Uitvoermap selecteren** - Kies waar de gesplitste bestanden opgeslagen moeten worden
4. **PDF splitsen** - Klik op "Split PDF" en wacht tot het proces voltooid is

## 🛠️ Voor Ontwikkelaars

### Lokaal Draaien

```bash
# Dependencies installeren
pip install -r requirements.txt

# Applicatie starten
python main.py
```

### Lokale Build

**Mac:**
```bash
pyinstaller --onedir --windowed --name "PDF_Splitter" main.py
```

**Windows:**
```bash
pyinstaller --onefile --windowed --name "PDF_Splitter" main.py
```

### Automatische Builds

Dit project gebruikt GitHub Actions om automatisch Windows en Mac executables te bouwen bij elke push naar de `main` branch.

## 📁 Project Structuur

```
PDF-Splitter/
├── .github/workflows/
│   └── build.yml          # GitHub Actions workflow
├── main.py                # GUI applicatie
├── pdf_splitter.py        # PDF splitting logic
├── requirements.txt       # Python dependencies
└── README.md              # Deze file
```

## 🔧 Technische Details

- **Platform**: Cross-platform (Windows en Mac)
- **Framework**: PyQt6 voor GUI
- **PDF Library**: pypdf voor PDF manipulatie
- **Build Tool**: PyInstaller voor standalone executables

## 📝 Licentie

Deze applicatie is gemaakt voor intern gebruik bij RyanRent & Co.

---

[English Version](README_EN.md)
