# PETG-Profile für den Kobra S1

Für den Anycubic Slicer Next, 0,4-Millimeter-Düse. Die Profile bauen auf den Originalprofilen von Anycubic auf und ändern nur, was in [`bauen.py`](bauen.py) steht.

| Profil | Wofür |
|---|---|
| 0.12 Sehr fein | kleine Teile mit feinen Details |
| 0.16 Fein | sichtbare Teile |
| 0.20 Standard | das meiste |
| 0.28 Grob | große, einfache Teile |
| 0.20 Schnell | Probedrucke |
| 0.20 Stabil | Teile, die Last tragen: fünf Wände, 30 Prozent Füllung |

## Was ich dabei gelernt habe

- **Überhänge** werden besser, wenn der Drucker dort langsamer wird, bei steilen Stellen bis auf 15 mm/s.
- **Kleine Teile** bekamen Bläschen, weil das Filament zu oft zurückgezogen wurde. Weniger Rückzüge in der Füllung haben das deutlich verbessert.
- **Stützen** lassen sich mit 0,2 mm Abstand noch von Hand lösen.

## Benutzen

`Karam_Kobra-S1_PETG_Presets.zip` herunterladen und im Slicer über „Datei“ und „Importieren“ einlesen. Das Filamentprofil passt zu meinem PETG. Fluss und Druckvorlauf (`filament_flow_ratio`, `pressure_advance`) solltest du für dein Filament selbst einstellen.

Zum Ändern die Werte in `bauen.py` anpassen und `python3 presets/bauen.py` ausführen.
