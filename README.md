# PDF Splitter

Een eenvoudige desktop applicatie om PDF-bestanden te splitsen in verschillende delen.

## Functies

- **Alle pagina's splitsen**: Elke pagina wordt een apart PDF-bestand
- **In tweeën splitsen**: PDF wordt verdeeld in twee gelijke delen
- **Van specifieke pagina splitsen**: Splits vanaf een bepaalde pagina (voor/na)
- **Aangepaste paginareeksen**: Specificeer exacte paginareeksen (bijv. 1-5, 6-10, 11-einde)

## Installatie

### Voor Windows gebruikers:
1. Download `PDF_Splitter.exe` uit de `dist` map
2. Dubbelklik op het bestand om de applicatie te starten
3. Geen extra installatie vereist!

### Voor Mac gebruikers:
1. Download `PDF_Splitter.app` uit de `dist` map
2. Dubbelklik op de applicatie om deze te starten
3. Mogelijk moet je de applicatie eerst goedkeuren in Systeemvoorkeuren > Beveiliging en privacy

## Gebruik

1. **PDF-bestand selecteren**:
   - Klik op "Browse PDF File" om een bestand te selecteren
   - Of sleep een PDF-bestand direct in het venster

2. **Splitsoptie kiezen**:
   - Selecteer een van de vier splitsopties
   - Vul indien nodig extra informatie in (pagina nummers, reeksen)

3. **Uitvoermap selecteren**:
   - Kies waar de gesplitste bestanden opgeslagen moeten worden
   - Standaard wordt dezelfde map als het originele bestand gebruikt

4. **PDF splitsen**:
   - Klik op "Split PDF" om het proces te starten
   - Wacht tot het proces voltooid is
   - Klik op "Open Output Folder" om de resultaten te bekijken

## Splitsopties uitgelegd

### Alle pagina's splitsen
Elke pagina wordt een apart PDF-bestand met de naam `origineel_pagina_X.pdf`

### In tweeën splitsen
Het PDF wordt verdeeld in twee gelijke delen:
- `origineel_part1.pdf` (eerste helft)
- `origineel_part2.pdf` (tweede helft)

### Van specifieke pagina splitsen
Kies een pagina waar je wilt splitsen:
- **Voor deze pagina**: Pagina's 1 tot (geselecteerde pagina - 1) en pagina's (geselecteerde pagina) tot einde
- **Na deze pagina**: Pagina's 1 tot (geselecteerde pagina) en pagina's (geselecteerde pagina + 1) tot einde

### Aangepaste paginareeksen
Specificeer exacte reeksen met komma's gescheiden:
- `1-5,6-10,11-end` - Pagina's 1-5, 6-10, en 11 tot einde
- `1,3,5-7` - Pagina 1, pagina 3, en pagina's 5-7
- `1-3,4-6` - Pagina's 1-3 en 4-6

## Technische details

- **Platform**: Cross-platform (Windows en Mac)
- **Taal**: Python met PyQt6 GUI
- **PDF bibliotheek**: pypdf
- **Build tool**: PyInstaller voor standalone executables

## Problemen oplossen

### Mac: "App kan niet worden geopend omdat de ontwikkelaar niet kan worden geverifieerd"
1. Ga naar Systeemvoorkeuren > Beveiliging en privacy
2. Klik op "Toch openen" naast de waarschuwing over PDF_Splitter
3. Of rechtsklik op de app en selecteer "Openen"

### Windows: Antivirus waarschuwing
Dit kan gebeuren omdat het een nieuwe executable is. Voeg de map toe aan de uitzonderingen van je antivirus software.

### PDF kan niet worden geladen
- Controleer of het bestand een geldig PDF is
- Zorg dat het bestand niet beschadigd is
- Probeer het PDF in een andere PDF-viewer te openen

## Ontwikkeling

Voor ontwikkelaars die de broncode willen aanpassen:

```bash
# Dependencies installeren
pip install -r requirements.txt

# Applicatie starten
python main.py

# Windows executable bouwen
build_windows.bat

# Mac applicatie bouwen
./build_mac.sh
```

## Licentie

Deze applicatie is gemaakt voor intern gebruik bij RyanRent & Co.
