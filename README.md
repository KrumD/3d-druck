# 3D-Druck

Eigene Teile und Druckprofile für meinen Anycubic Kobra S1.

![Kaffeebecher, Flaschenhalter und Spielhäuschen](titel.png)

Hier sammle ich Teile, die ich selbst entworfen habe, und die Einstellungen, mit denen ich sie drucke. Am Anfang steht meist eine praktische Frage aus dem Haushalt. Danach messe ich nach, lasse mir beim Modell von KI (Claude) helfen und drucke zuerst nur die kritische Stelle.

## Modelle

| Teil | Worum es geht | Stand |
|---|---|---|
| [Kaffeebecher](modelle/kaffeebecher) | Schraubbecher für genau 18 Gramm Kaffeebohnen | Prototyp |
| [Flaschenhalter](modelle/flaschenhalter) | hält eine Glasflasche in der Spülmaschine, eingeklipst zwischen den Tellerspießen | nach Probedrucken gebaut |
| [Spielhäuschen](modelle/spielhaeuschen) | kleines Haus als Vergleichsteil für die Druckprofile | 24 Stück gedruckt |

Zu jedem Teil gibt es die STL-Datei zum Drucken und die STEP-Datei zum Ändern. Beim Becher und beim Häuschen liegt auch die Quelle dabei (`.part`), dort stehen alle Maße als benannte Werte. Alle Teile liegen richtig herum und brauchen keine Stützen.

## Druckprofile

Unter [`presets`](presets) liegen sechs Profile und ein Filamentprofil für PETG mit 0,4-Millimeter-Düse, von „0.12 Sehr fein“ bis „0.20 Stabil“.

## Prüfen

```sh
pip install trimesh numpy scipy networkx
python3 pruefen.py                      # Sind die Modelle geschlossen und passen sie auf den Drucker?
python3 presets/bauen.py --pruefen      # Passen die Profile zum Skript?
```

Beides läuft auch bei jeder Änderung automatisch.

## English summary

Parts I designed for my Anycubic Kobra S1 and the PETG print profiles I use: a screw-top cup for exactly 18 grams of coffee beans, a clip-in holder for glass bottles in the dishwasher and a small house for comparing profiles. Each part comes as STL and STEP. I measure and test, and AI (Claude) helps me build the models.

## Lizenz

Modelle: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), Nennung „Karam Doudieh“ genügt. Skripte und Profile: [MIT](LICENSE).
