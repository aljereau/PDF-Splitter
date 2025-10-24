# Windows Security Warning - Oplossing

## Het Probleem

Windows SmartScreen geeft waarschuwingen voor de PDF Splitter omdat deze niet digitaal gesigneerd is met een certificaat. Dit is normaal en de app is veilig.

## Oplossing 1: "Toch uitvoeren" (Snelst)

Wanneer je deze waarschuwing ziet:
```
"Kan geen toegang krijgen tot het opgegeven apparaat, pad of bestand.
Mogelijk hebt u niet de juiste toegangsmachtigingen voor het item."
```

**Stappen:**
1. **Rechtsklik** op `PDF_Splitter.exe`
2. Klik op **"Eigenschappen"** / **"Properties"**
3. Onderaan zie je: **"Deze file komt van een andere computer en is mogelijk geblokkeerd"**
4. Vink aan: **"Deblokkeren"** / **"Unblock"**
5. Klik **"Toepassen"** / **"Apply"**
6. Klik **"OK"**
7. **Dubbelklik** nu op de .exe - het werkt!

## Oplossing 2: Windows Defender Uitzondering

Als de app niet wil starten:

1. Open **Windows Security** / **Windows Beveiliging**
2. Ga naar **Virus & threat protection** / **Virus- en bedreigingsbeveiliging**
3. Klik op **Manage settings** / **Instellingen beheren**
4. Scroll naar **Exclusions** / **Uitsluitingen**
5. Klik **Add or remove exclusions** / **Uitsluitingen toevoegen of verwijderen**
6. Klik **Add an exclusion** / **Uitsluiting toevoegen**
7. Kies **Folder** / **Map**
8. Selecteer de map waar `PDF_Splitter.exe` staat
9. De app werkt nu zonder waarschuwingen

## Oplossing 3: Portable Versie (Aanbevolen)

Download **`PDF_Splitter_Windows_Portable.zip`** in plaats van de .exe:

1. **Download** `PDF_Splitter_Windows_Portable.zip`
2. **Rechtsklik** op het zip-bestand → **Extract All**
3. **Open** de geëxtraheerde map
4. **Rechtsklik** op `PDF_Splitter.exe` → **Eigenschappen**
5. Klik **"Deblokkeren"** onderaan
6. **Dubbelklik** op `PDF_Splitter.exe`
7. Klaar!

## Waarom Gebeurt Dit?

- De app is niet digitaal gesigneerd met een Microsoft code signing certificaat (kost €300+ per jaar)
- Windows SmartScreen blokkeert standaard unsigned apps
- Dit is een standaard beveiligingsmaatregel
- **De app is 100% veilig** - het is open source code die je kunt inspecteren

## Voor IT Beheerders

Als je de app wilt uitrollen naar meerdere computers:

1. **Download** de portable versie
2. **Pak uit** op een netwerkshare
3. **Voeg toe** aan Windows Defender uitsluitingen via Group Policy
4. Of: **Sign de executable** met je eigen code signing certificaat

## Alternatief: Run vanaf Python

Als je Python hebt geïnstalleerd:

```bash
pip install -r requirements.txt
python main.py
```

Dan heb je geen .exe nodig en geen security waarschuwingen!

## Hulp Nodig?

Neem contact op met de IT afdeling of de ontwikkelaar voor hulp.

