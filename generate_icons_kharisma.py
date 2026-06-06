#!/usr/bin/env python3
"""Génère les icônes PWA de KHARISMA — Χ bronze sur noir. Ghost Ecosystem."""
from PIL import Image, ImageDraw
import os

NOIR = (10, 10, 10)
BRONZE = (212, 168, 67)
BRONZE_DIM = (154, 124, 52)
SS = 4  # super-sampling pour des bords nets

def dessiner(taille, maskable=False):
    s = taille * SS
    img = Image.new("RGB", (s, s), NOIR)
    d = ImageDraw.Draw(img)
    c = s / 2
    # zone utile : 0.82 normal, 0.66 pour maskable (safe zone)
    rayon = s * (0.33 if maskable else 0.40)

    # anneau bronze
    lw = max(2, int(s * 0.018))
    d.ellipse([c - rayon, c - rayon, c + rayon, c + rayon],
              outline=BRONZE_DIM, width=lw)

    # le Χ (chi) — deux traits diagonaux épais
    br = rayon * 0.52          # demi-longueur des branches
    tw = max(3, int(s * 0.055))  # épaisseur du trait
    d.line([c - br, c - br, c + br, c + br], fill=BRONZE, width=tw)
    d.line([c - br, c + br, c + br, c - br], fill=BRONZE, width=tw)

    # point central pour adoucir le croisement
    pr = tw * 0.62
    d.ellipse([c - pr, c - pr, c + pr, c + pr], fill=BRONZE)

    return img.resize((taille, taille), Image.LANCZOS)

os.makedirs("icons", exist_ok=True)
cibles = [
    ("icons/icon-192.png", 192, False),
    ("icons/icon-512.png", 512, False),
    ("icons/icon-maskable-512.png", 512, True),
]
for chemin, t, mask in cibles:
    dessiner(t, mask).save(chemin, "PNG")
    print(f"  {chemin}  ({t}x{t}{', maskable' if mask else ''})")
print("Icônes générées.")
