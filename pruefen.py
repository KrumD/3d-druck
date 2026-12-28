#!/usr/bin/env python3
"""Prüft alle STL-Dateien: geschlossen, ein Körper, liegt auf dem Druckbett und passt auf den Kobra S1."""
import pathlib
import sys

import trimesh

BETT = (250, 250, 250)  # Bauraum des Kobra S1 in mm
fehler = []
for datei in sorted(pathlib.Path(__file__).parent.glob("modelle/**/*.stl")):
    netz = trimesh.load(datei)
    masse = netz.extents
    probleme = [text for schlecht, text in (
        (not netz.is_watertight, "nicht geschlossen"),
        (netz.body_count != 1, f"{netz.body_count} Körper statt einem"),
        (abs(netz.bounds[0][2]) > 0.01, "liegt nicht bei z = 0"),
        (any(m > b for m, b in zip(masse, BETT)), "zu groß für den Bauraum"),
    ) if schlecht]
    print(f"{datei.name:24} {masse[0]:6.1f} x {masse[1]:6.1f} x {masse[2]:5.1f} mm  {netz.volume / 1000:6.1f} cm³  {', '.join(probleme) or 'in Ordnung'}")
    fehler += probleme
sys.exit(1 if fehler else 0)
