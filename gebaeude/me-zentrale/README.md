# ME-Gebäude

**Entwurf einblenden** zeigt in der 3D-Ansicht die geplanten blauen Lichtlinien und Quarzstreifen an den Fassaden, vier Leuchtringe und eine Dachantenne. Die Ergänzungen liegen in [entwurf.json](entwurf.json) getrennt vom importierten Modell.

Zentrale des AE2-Hauptsystems: ein ME Controller als Säule in der Mitte, vier Drive-Bänke mit je 16 ME Extended Drives in den Ecken, oben ein ME Wireless Hub.

| Datei | Inhalt |
| --- | --- |
| [gebaeude.json](gebaeude.json) | Steckbrief für die Website |
| [modell.json](modell.json) | Blockmodell, erzeugt als Ausschnitt aus [schematics/campus.nbt](../../schematics/campus.nbt) |
| [konfig.json](konfig.json) | Teile mit Position (für die Hover-Ansicht) |
| [konfig.md](konfig.md) | Technik und Konfiguration zum Lesen |

Modell neu erzeugen, wenn die Schematic ersetzt wurde:

```
python3 tools/modell-aus-schematic.py gebaeude/me-zentrale
```
