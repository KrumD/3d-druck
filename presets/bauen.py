#!/usr/bin/env python3
"""Erzeugt meine PETG-Presets für den Anycubic Kobra S1 (0,4-mm-Düse).

    python3 presets/bauen.py            schreibt prozess/, filament/ und das Paket zum Importieren
    python3 presets/bauen.py --pruefen  prüft nur, ob die Dateien zu diesem Skript passen

Alle Presets bauen auf den Originalprofilen von Anycubic auf und ändern nur, was hier steht.
"""
import json
import pathlib
import sys
import zipfile

ORT = pathlib.Path(__file__).resolve().parent
PAKET = ORT / "Karam_Kobra-S1_PETG_Presets.zip"
VERSION = "2.3.1.10"

# Gilt für alle Varianten. Die Werte stammen aus den Testdrucken für Überhänge, Brücken, Stützen und Fäden.
GEMEINSAM = {
    # Brücken und Überhänge: langsam, damit nichts durchhängt
    "bridge_speed": "50", "thick_internal_bridges": "1",
    "enable_overhang_speed": "1", "overhang_2_4_speed": "50", "overhang_3_4_speed": "25", "overhang_4_4_speed": "15",
    "slowdown_for_curled_perimeters": "1", "overhang_reverse": "0",
    # Fäden: Wege über Außenwände vermeiden. Weniger Rückzüge in der Füllung verhindern Bläschen bei kleinen Teilen.
    "reduce_crossing_wall": "1", "reduce_infill_retraction": "1",
    # Naht und Wände
    "seam_position": "back", "seam_slope_type": "none", "wall_generator": "classic",
    "wall_sequence": "inner wall/outer wall", "only_one_wall_top": "1",
    "ensure_vertical_shell_thickness": "ensure_all", "alternate_extra_wall": "0",
    # Stützen: mit etwas Abstand, damit sie sich von Hand lösen lassen
    "enable_support": "0", "support_type": "normal(auto)", "support_threshold_angle": "25", "bridge_no_support": "1",
    "support_on_build_plate_only": "0", "support_interface_top_layers": "3", "support_interface_spacing": "0",
    "support_ironing": "1", "support_ironing_flow": "10%", "support_ironing_spacing": "0.1",
    "support_top_z_distance": "0.2", "support_bottom_z_distance": "0.28", "support_object_xy_distance": "0.45",
    # Glätten ist aus, die Werte stehen bereit
    "ironing_type": "no ironing", "ironing_flow": "25%", "ironing_spacing": "0.1", "ironing_speed": "30",
    # Erste Schicht, Decke und Füllung
    "initial_layer_print_height": "0.2", "initial_layer_speed": "50", "initial_layer_infill_speed": "80",
    "top_shell_thickness": "1", "sparse_infill_pattern": "gyroid", "sparse_infill_density": "15%", "print_flow_ratio": "1",
}


def variante(schicht, waende, oben, unten, aussen, innen, voll, deckflaeche, **mehr):
    """Schichthöhe in mm, Zahl der Wände und Schichten, Geschwindigkeiten in mm/s."""
    return {
        "layer_height": str(schicht), "wall_loops": str(waende), "top_shell_layers": str(oben), "bottom_shell_layers": str(unten),
        "outer_wall_speed": str(aussen), "inner_wall_speed": str(innen), "sparse_infill_speed": str(innen),
        "internal_solid_infill_speed": str(voll), "gap_infill_speed": str(min(innen, 100)), "top_surface_speed": str(deckflaeche), **mehr,
    }


PROZESSE = {
    "Karam PETG 0.12 Sehr fein": variante(0.12, 3, 8, 5, 100, 140, 130, 90),
    "Karam PETG 0.16 Fein": variante(0.16, 3, 7, 4, 100, 125, 125, 100),
    "Karam PETG 0.20 Standard": variante(0.2, 3, 6, 4, 100, 115, 115, 100),
    "Karam PETG 0.28 Grob": variante(0.28, 2, 5, 3, 95, 100, 100, 90),
    "Karam PETG 0.20 Schnell": variante(0.2, 2, 5, 3, 145, 145, 150, 130, sparse_infill_density="12%", top_shell_thickness="0.8"),
    "Karam PETG 0.20 Stabil": variante(
        0.2, 5, 6, 5, 80, 100, 100, 100, sparse_infill_density="30%", alternate_extra_wall="1",
        ensure_vertical_shell_thickness="ensure_moderate", infill_wall_overlap="20%", print_flow_ratio="1.02"),
}

FILAMENT = "Karam PETG Normal"
FILAMENTWERTE = {
    "nozzle_temperature_initial_layer": ["240"], "nozzle_temperature": ["235"], "filament_max_volumetric_speed": ["12"],
    "cool_plate_temp": ["70"], "cool_plate_temp_initial_layer": ["70"],
    "filament_retraction_length": ["1.7"], "filament_retraction_speed": ["60"], "filament_retract_before_wipe": ["70%"],
    "overhang_fan_speed": ["100"], "filament_flow_ratio": ["0.87"], "pressure_advance": ["0.04"], "enable_pressure_advance": ["1"],
}


def dateien():
    aus = {}
    for name, werte in PROZESSE.items():
        aus[f"prozess/{name}.json"] = {
            "type": "process", "from": "User", "inherits": "0.20mm Standard @Anycubic Kobra S1 0.4 nozzle",
            "name": name, "print_settings_id": name, "version": VERSION, **GEMEINSAM, **werte}
    aus[f"filament/{FILAMENT}.json"] = {
        "type": "filament", "from": "User", "inherits": "Anycubic PETG @Anycubic Kobra S1 0.4 nozzle",
        "name": FILAMENT, "filament_settings_id": [FILAMENT], "version": VERSION, **FILAMENTWERTE}
    return {pfad: json.dumps(inhalt, indent=4, ensure_ascii=False) + "\n" for pfad, inhalt in aus.items()}


def main():
    soll = dateien()
    if "--pruefen" in sys.argv:
        falsch = [p for p, t in soll.items() if not (ORT / p).exists() or (ORT / p).read_text(encoding="utf-8") != t]
        zuviel = [str(p.relative_to(ORT)) for d in ("prozess", "filament") for p in (ORT / d).glob("*.json") if str(p.relative_to(ORT)) not in soll]
        if falsch or zuviel:
            sys.exit(f"Bitte bauen.py neu ausführen. Weicht ab: {falsch}, zu viel: {zuviel}")
        print(f"In Ordnung: {len(soll)} Presets")
        return
    for pfad, text in soll.items():
        (ORT / pfad).parent.mkdir(exist_ok=True)
        (ORT / pfad).write_text(text, encoding="utf-8")
    # Der Slicer erwartet im Paket die Ordner process/ und filament/
    with zipfile.ZipFile(PAKET, "w", zipfile.ZIP_DEFLATED) as z:
        for pfad, text in soll.items():
            z.writestr(zipfile.ZipInfo(pfad.replace("prozess/", "process/"), (2026, 12, 26, 12, 0, 0)), text)
    print(f"Geschrieben: {len(soll)} Presets und {PAKET.name}")


if __name__ == "__main__":
    main()
