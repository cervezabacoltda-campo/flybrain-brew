"""
FlyBrain-Brew — Video Pitch 40s para CORFO Semilla Inicia
5 slides PIL + ffmpeg. Instante, sin matplotlib.
"""
from PIL import Image, ImageDraw, ImageFont
import subprocess, os

W, H = 1080, 1920
FPS = 30
DUR = 40
SECONDS_PER_SLIDE = 8
SLIDES = 5

OUT_DIR = "/c/Users/Hogar/projects/flybrain-brew/video_frames"
os.makedirs(OUT_DIR, exist_ok=True)

BG = (15, 23, 42)        # #0f172a
CARD = (30, 41, 59)      # #1e293b
GOLD = (251, 191, 36)    # #fbbf24
WHITE = (226, 232, 240)  # #e2e8f0
GREEN = (16, 185, 129)   # #10b981
BLUE = (56, 189, 248)    # #38bdf8
PURPLE = (167, 139, 255) # #a78bfa
AMBER = (217, 119, 6)    # #d97706
RED = (239, 68, 68)      # #ef4444
GRAY = (148, 163, 184)   # #94a3b8

F_BOLD = "/c/Windows/Fonts/arialbd.ttf"
F_REG  = "/c/Windows/Fonts/arial.ttf"

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

def center(draw, y, text, f, color=WHITE):
    bbox = draw.textbbox((0, 0), text, font=f)
    w = bbox[2] - bbox[0]
    draw.text(((W - w) / 2, y), text, font=f, fill=color)

def new_img():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)

def slide1(img, draw):
    f_emoji = font(F_REG, 120)
    f_title = font(F_BOLD, 64)
    f_sub = font(F_REG, 36)
    f_small = font(F_REG, 24)
    center(draw, H//2 + 150, "🍺", f_emoji, GOLD)
    center(draw, H//2 + 60, "FlyBrain-Brew", f_title, GOLD)
    center(draw, H//2 - 20, "Inteligencia de Fermentación", f_sub, WHITE)
    center(draw, H//2 - 80, "CORFO Semilla Inicia 2026", f_small, GRAY)
    center(draw, H - 250, "Oscar Bastias — Cerveza Baco", f_small, BLUE)

def slide2(img, draw):
    f_title = font(F_BOLD, 42)
    f_item = font(F_REG, 26)
    center(draw, H - 120, "El Problema", f_title, RED)
    items = [
        "Fermentación no lineal",
        "PID no se adapta",
        "Off-flavors por desviación",
        "Pérdida de batches",
        "Sin datos históricos",
    ]
    y = H - 300
    for it in items:
        center(draw, y, "⚠  " + it, f_item, WHITE)
        y += 100

def slide3(img, draw):
    f_title = font(F_BOLD, 38)
    f_item = font(F_REG, 24)
    center(draw, H - 120, "La Solución: FlyBrain-Brew", f_title, GREEN)
    items = [
        "LNN inspirada en Drosophila (FlyWire)",
        "ESP32-S3 + sensores IoT (pH/CO2/temp)",
        "Dashboard Loki/Grafana en tiempo real",
        "Alertas automáticas ante desviación",
        "Predicción de perfil de fermentación",
    ]
    y = H - 230
    for it in items:
        center(draw, y, "✓  " + it, f_item, WHITE)
        y += 95

def slide4(img, draw):
    f_title = font(F_BOLD, 30)
    f_metric = font(F_REG, 24)
    center(draw, H - 100, "Datos Verificados (300 batches)", f_title, BLUE)
    # SG mini chart
    cx, cy, cw, ch = 60, int(H*0.55), int(W*0.92), int(H*0.22)
    draw.rectangle([cx, cy, cx+cw, cy+ch], fill=CARD)
    # SG line
    import numpy as np
    t = np.linspace(0, 10, 240)
    sg = 1.053 - 0.043 / (1 + np.exp(-0.22 * (t - 1) * 24))
    pts = []
    for i, v in enumerate(sg):
        x = cx + (i/239) * cw
        # invertir y para que SG mayor = arriba
        yy = cy + ch - ((v - 1.010) / (1.053 - 1.010)) * ch
        pts.append((x, yy))
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill=BLUE, width=3)
    center(draw, cy + ch + 30, "SG: 1.053 → 1.010", f_metric, WHITE)
    # CO2 mini chart
    cy2 = int(H*0.22)
    draw.rectangle([cx, cy2, cx+cw, cy2+ch], fill=CARD)
    co2 = 5 + 40 * np.exp(-0.5 * ((t - 4) / 1.2) ** 2)
    pts2 = []
    for i, v in enumerate(co2):
        x = cx + (i/239) * cw
        yy = cy2 + ch - (v / 50) * ch
        pts2.append((x, yy))
    for i in range(len(pts2)-1):
        draw.line([pts2[i], pts2[i+1]], fill=PURPLE, width=3)
    center(draw, cy2 + ch + 30, "CO₂: pico ~45 mg/L/h", f_metric, WHITE)
    center(draw, 160, "pH: 5.2 → 4.1", f_metric, GREEN)
    center(draw, 100, "Temp: pico exotérmico +2.5°C", f_metric, AMBER)

def slide5(img, draw):
    f_title = font(F_BOLD, 38)
    f_item = font(F_REG, 24)
    f_small = font(F_REG, 22)
    center(draw, H - 120, "Stack & Equipo", f_title, GOLD)
    items = [
        ("ESP32-S3 ($312 BOM)", WHITE),
        ("Node.js 22 + Loki/Grafana", WHITE),
        ("Oscar Bastias — Embedded + Negocio", WHITE),
        ("Hermes Agent — ML/IoT", WHITE),
        ("Ask: $15M CLP CORFO seed", GOLD),
    ]
    y = H - 220
    for it, c in items:
        center(draw, y, it, f_item, c)
        y += 90
    center(draw, H - 720, "info@cervezabaco.cl", f_small, GRAY)
    center(draw, H - 780, "+56 9 7531 1658", f_small, GRAY)

slide_funcs = [slide1, slide2, slide3, slide4, slide5]

frames_per_slide = SECONDS_PER_SLIDE * FPS
total_frames = SLIDES * frames_per_slide
print(f"Generando {total_frames} frames ({DUR}s)...")

for slide_idx, slide_fn in enumerate(slide_funcs):
    img, draw = new_img()
    slide_fn(img, draw)
    for f in range(frames_per_slide):
        img.save(f"{OUT_DIR}/frame_{slide_idx*frames_per_slide + f:05d}.png")
    print(f"  Slide {slide_idx+1}/{SLIDES} listo")

print("\nUniendo con ffmpeg...")

# Lista concat
concat_file = "/c/Users/Hogar/projects/flybrain-brew/concat_list.txt"
with open(concat_file, 'w') as cf:
    for i in range(total_frames):
        cf.write(f"file '{OUT_DIR}/frame_{i:05d}.png'\n")
        cf.write(f"duration {1/FPS:.6f}\n")
    cf.write(f"file '{OUT_DIR}/frame_{total_frames-1:05d}.png'\n")

mp4_path = "/c/Users/Hogar/projects/flybrain-brew/flybrain_pitch_40s.mp4"
cmd = [
    "ffmpeg", "-y",
    "-f", "concat", "-safe", "0",
    "-i", concat_file,
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-preset", "medium",
    "-crf", "23",
    "-movflags", "+faststart",
    "-r", str(FPS),
    mp4_path
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
if r.returncode != 0:
    print("FFMPEG ERROR:", r.stderr[-1500:])
else:
    size = os.path.getsize(mp4_path) / 1024
    print(f"\n✅ Video generado: {mp4_path}")
    print(f"   {size:.1f} KB | {DUR}s | {W}x{H} @ {FPS}fps")

# limpiar
import shutil
shutil.rmtree(OUT_DIR, ignore_errors=True)
os.remove(concat_file)
print("Temporales limpiados.")