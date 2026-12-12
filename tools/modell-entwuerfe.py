"""Ergänzungen für die beiden importierten Gebäude, jeweils in Plankoordinaten.

python3 tools/modell-entwuerfe.py
Schreibt nur entwurf.json. Die Website legt die zusätzlichen Blöcke über das
jeweilige Weltmodell. Belegte Positionen bleiben beim Import und Anzeigen frei
von Dekoration. Die Entwürfe orientieren sich an der bisherigen Gebäudeform.
"""
import json
import math
from pathlib import Path

GEBAEUDE = Path(__file__).resolve().parents[1] / "gebaeude"

MATERIAL = {
    "quartz": ("smooth_quartz", "#ece6df"),
    "kupfer": ("waxed_cut_copper", "#c87550"),
    "wabe": ("honeycomb_block", "#ed9a16"),
    "glas": ("glass", "#c0d8de"),
    "licht": ("sea_lantern", "#c8dcd4"),
    "gras": ("grass_block", "#6a9a45"),
    "weiss": ("oxeye_daisy", "#f7f6e2"),
    "gelb": ("dandelion", "#f2d43a"),
    "blau": ("cornflower", "#4a6fe0"),
    "dunkel": ("black_concrete", "#202634"),
    "eis": ("light_blue_concrete", "#40a8d7"),
}


def wabenhaus(plan, geb, bestand):
    # Sechs bepflanzte Waben um eine leuchtende Mitte, je ein Blütenton pro Dach.
    blume = {"foyer": "gelb", "lab": "blau", "tech": "weiss"}
    for zelle in geb["zellen"]:
        if zelle["id"] not in blume:
            continue
        x0, z0 = zelle["ursprung"]
        y = zelle["dach"] + 1
        for x in range(x0, x0 + 26):
            for z in range(z0, z0 + 23):
                if (x, y - 1, z) not in bestand:
                    continue
                u, v = x - x0 - 12.5, z - z0 - 11
                for a, b in ((0, 0), (0, 6), (0, -6), (5, 3), (5, -3), (-5, 3), (-5, -3)):
                    r = max(abs(v - b), abs(u - a) * math.sqrt(3) / 2 + abs(v - b) / 2)
                    if r > 2.8:
                        continue
                    if r > 1.8:
                        plan[x, y, z] = "kupfer"
                    elif a == b == 0:
                        plan[x, y, z] = "licht" if r < 1 else "wabe"
                    else:
                        plan[x, y, z] = "gras"
                        if r <= 1.4:
                            plan[x, y + 1, z] = blume[zelle["id"]]

    # Der gläserne Honigturm bekommt umlaufende Kupferreifen und eine Laterne.
    turm = next(z for z in geb["zellen"] if z["id"] == "tower")
    cx, cz = turm["ursprung"][0] + 12.5, turm["ursprung"][1] + 11.5
    dach = turm["turm"]
    for x in range(int(cx) - 7, int(cx) + 9):
        for z in range(int(cz) - 7, int(cz) + 9):
            u, v = abs(x - cx), abs(z - cz)
            r = math.hypot(u, v)
            if 6.1 <= r < 7.3:
                for y in range(turm["dach"] + 1, dach + 1):
                    if min(u, v) < 1:
                        plan[x, y, z] = "licht" if (dach - y) % 6 == 3 else "kupfer"
                    elif y == dach or (dach - y) % 6 == 3:
                        plan[x, y, z] = "wabe"
            for h, radius in enumerate((5.6, 4.7, 3.7, 2.6, 1.5), 1):
                if r <= radius:
                    plan[x, dach + h, z] = "licht" if h == 5 else "kupfer" if min(u, v) < 1 else "glas"


def me_zentrale(plan, geb, bestand):
    # Die Dachplatte bildet den Umriss auch an den Einbuchtungen zwischen den Türmen.
    dach = {(x, z) for x, y, z in bestand if y == 82}
    saum = {(x + dx, z + dz) for x, z in dach for dx in (-1, 0, 1) for dz in (-1, 0, 1)} - dach
    for x, z in saum:
        u, v = abs(x - 26), abs(z - 26)
        # Sockel, Technikgeschoss und oberer Abschluss.
        for y in (6, 49, 50, 56, 57, 81, 82):
            plan[x, y, z] = "eis" if y in (50, 56, 81) else "dunkel"
        # Vertikale Leiterbahnen an den vier Rundungen. Die Fensterachsen bleiben frei.
        if min(u, v) < 5:
            continue
        abstand = abs(u - v)
        for y in range(7, 81):
            if 49 <= y <= 57:
                continue
            if max(u, v) == 27 and y > 57 and abs(min(u, v) - 15) <= 2:
                # Helle, nach oben schmaler werdende Streifen auf den Stirnseiten.
                breite = abs(min(u, v) - 15)
                if 60 + breite * 3 <= y <= 79 - breite * 3:
                    plan[x, y, z] = "licht" if breite == 0 else "eis" if breite == 1 else "dunkel"
            elif abstand <= 2:
                plan[x, y, z] = "eis" if abstand <= 1 else "dunkel"
                if y in (12, 24, 36, 44, 62, 76):
                    plan[x, y, z] = "licht"
            elif abstand == 3 or (y > 57 and abstand in (10, 11)):
                plan[x, y, z] = "quartz"
            elif y > 57 and abs(y - 69) + abstand in (8, 9):
                plan[x, y, z] = "licht" if abstand >= 8 else "eis"

    # Vier Leuchtringe und eine gestufte Antenne über dem zentralen Aufbau.
    for cx in (17, 35):
        for cz in (17, 35):
            for x in range(cx - 5, cx + 6):
                for z in range(cz - 5, cz + 6):
                    r = math.hypot(x - cx, z - cz)
                    if r <= 5.2:
                        plan[x, 98, z] = "dunkel" if r < 3.8 else "eis"
                    if r < 2:
                        plan[x, 99, z] = "licht"
    for h, r in enumerate((4, 3, 3, 2, 1, 1, 0, 0, 0, 0, 0)):
        for x in range(-r, r + 1):
            for z in range(-r, r + 1):
                if x*x + z*z <= r*r:
                    plan[26+x, 96+h, 26+z] = "licht" if h in (2, 5, 10) else "eis" if h > 5 else "dunkel"


def schreibe(gid, generator):
    ordner = GEBAEUDE / gid
    geb = json.loads((ordner / "gebaeude.json").read_text(encoding="utf-8"))
    modell = json.loads((ordner / "modell.json").read_text(encoding="utf-8"))
    bestand = {(x, y, z) for x, y, z, *_ in modell["bloecke"]}
    plan = {}
    generator(plan, geb, bestand)
    for pos in bestand:
        plan.pop(pos, None)
    sorten = sorted(set(plan.values()))
    palette = []
    for key in sorten:
        name, farbe = MATERIAL[key]
        palette.append({"id": "minecraft:" + name, "name": name.replace("_", " ").title(),
                        "farbe": farbe, "transparent": key == "glas", "klein": key in ("gelb", "weiss", "blau")})
    bloecke = [[x, y, z, sorten.index(key)] for (x, y, z), key in sorted(plan.items())]
    ziel = ordner / geb["dateien"]["entwurf"]
    ziel.write_text(json.dumps({"palette": palette, "bloecke": bloecke}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"{gid}: {len(bloecke)} zusätzliche Blöcke")


if __name__ == "__main__":
    schreibe("wabenhaus", wabenhaus)
    schreibe("me-zentrale", me_zentrale)
