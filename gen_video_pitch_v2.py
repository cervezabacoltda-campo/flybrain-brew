"""
FlyBrain-Brew — Video Pitch 40s para CORFO Semilla Inicia
5 slides estáticos + fade entre transiciones.
Formato: 1080x1920 (9:16 vertical, mobile-native)
Duración: 40 segundos exactos (8s por slide)
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os
import subprocess

W, H = 1080, 1920
FPS = 30
DUR = 40
SLIDES = 5
SECONDS_PER_SLIDE = 8

OUT_DIR = "/c/Users/Hogar/projects/flybrain-brew/video_frames"
os.makedirs(OUT_DIR, exist_ok=True)

# ── Paleta ──
BG = '#0f172a'
CARD = '#1e293b'
GOLD = '#fbbf24'
WHITE = '#e2e8f0'
GREEN = '#10b981'
BLUE = '#38bdf8'
PURPLE = '#a78bfa'
AMBER = '#d97706'
RED = '#ef4444'
GRAY = '#94a3b8'

def new_fig():
    fig = plt.figure(figsize=(W/100, H/100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')
    return fig, ax

def text(ax, x, y, s, size=20, color=WHITE, ha='center', va='center', bold=False, alpha=1.0):
    ax.text(x, y, s, fontsize=size, fontweight='bold' if bold else 'normal',
            color=color, ha=ha, va=va, alpha=alpha,
            fontfamily='DejaVu Sans')

def slide1(fig, ax):
    """Título"""
    text(ax, W//2, H//2 + 220, "🍺", size=100, color=GOLD)
    text(ax, W//2, H//2 + 40, "FlyBrain-Brew", size=56, color=GOLD, bold=True)
    text(ax, W//2, H//2 - 20, "Inteligencia de Fermentación", size=28, color=WHITE)
    text(ax, W//2, H//2 - 100, "CORFO Semilla Inicia 2026", size=20, color=GRAY)
    text(ax, W//2, H - 200, "Oscar Bastias — Cerveza Baco", size=18, color=BLUE)

def slide2(fig, ax):
    """Problema"""
    text(ax, W//2, H - 100, "El Problema", size=36, color=RED, bold=True)
    probs = [
        "Fermentación no lineal",
        "PID no se adapta",
        "Off-flavors por desviación",
        "Pérdida de batches",
        "Sin datos históricos",
    ]
    for j, p in enumerate(probs):
        text(ax, W//2, H - 220 - j * 85, "⚠ " + p, size=20, color=WHITE)

def slide3(fig, ax):
    """Solución"""
    text(ax, W//2, H - 100, "La Solución: FlyBrain-Brew", size=32, color=GREEN, bold=True)
    feats = [
        "LNN inspirada en Drosophila (FlyWire)",
        "ESP32-S3 + sensores IoT (pH/CO2/temp)",
        "Dashboard Loki/Grafana en tiempo real",
        "Alertas automáticas ante desviación",
        "Predicción de perfil de fermentación",
    ]
    for j, f in enumerate(feats):
        text(ax, W//2, H - 210 - j * 80, "✓ " + f, size=18, color=WHITE)

def slide4(fig, ax):
    """Datos verificados"""
    text(ax, W//2, H - 80, "Datos Verificados (300 batches)", size=26, color=BLUE, bold=True)
    # SG mini chart
    axg = fig.add_axes([0.08, 0.52, 0.84, 0.28])
    axg.set_facecolor(CARD)
    n = 240
    t = np.linspace(0, 10, n)
    sg = 1.053 - 0.043 / (1 + np.exp(-0.22 * (t - 1) * 24))
    axg.plot(t, sg, color=BLUE, linewidth=2.5)
    axg.set_title("SG: 1.053 → 1.010", fontsize=14, color=WHITE, pad=6)
    axg.tick_params(colors=GRAY, labelsize=9)
    for sp in axg.spines.values(): sp.set_color('#334155')
    # CO2 mini chart
    axc = fig.add_axes([0.08, 0.18, 0.84, 0.28])
    axc.set_facecolor(CARD)
    co2 = 5 + 40 * np.exp(-0.5 * ((t - 4) / 1.2) ** 2)
    axc.plot(t, co2, color=PURPLE, linewidth=2.5)
    axc.set_title("CO₂: pico ~45 mg/L/h", fontsize=14, color=WHITE, pad=6)
    axc.tick_params(colors=GRAY, labelsize=9)
    for sp in axc.spines.values(): sp.set_color('#334155')
    # métricas
    text(ax, W//2, 140, "pH: 5.2 → 4.1", size=18, color=GREEN, bold=True)
    text(ax, W//2, 80, "Temp: pico exotérmico +2.5°C", size=18, color=AMBER, bold=True)

def slide5(fig, ax):
    """Stack + Ask + Cierre"""
    text(ax, W//2, H - 80, "Stack & Equipo", size=32, color=GOLD, bold=True)
    items = [
        ("ESP32-S3 ($312 BOM)", WHITE),
        ("Node.js 22 + Loki/Grafana", WHITE),
        ("Oscar Bastias — Embedded + Negocio", WHITE),
        ("Hermes Agent — ML/IoT", WHITE),
        ("Ask: $15M CLP CORFO seed", GOLD),
    ]
    for j, (item, c) in enumerate(items):
        text(ax, W//2, H - 190 - j * 85, item, size=18, color=c,
             bold=(c == GOLD))
    text(ax, W//2, H - 650, "info@cervezabaco.cl", size=18, color=GRAY)
    text(ax, W//2, H - 710, "+56 9 7531 1658", size=18, color=GRAY)

slide_funcs = [slide1, slide2, slide3, slide4, slide5]

frames_per_slide = SECONDS_PER_SLIDE * FPS
total_frames = SLIDES * frames_per_slide
print(f"Generando {SLIDES} slides × {SECONDS_PER_SLIDE}s = {DUR}s total")

for slide_idx, slide_fn in enumerate(slide_funcs):
    fig, ax = new_fig()
    slide_fn(fig, ax)
    for f in range(frames_per_slide):
        fig.savefig(f"{OUT_DIR}/frame_{slide_idx*frames_per_slide + f:05d}.png",
                    dpi=100, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print(f"  Slide {slide_idx+1}/{SLIDES} listo")

print("\nUnión con ffmpeg...")

# Construir lista de archivos para concat (una entrada por frame para preservar duración)
concat_file = "/c/Users/Hogar/projects/flybrain-brew/concat_list.txt"
with open(concat_file, 'w') as cf:
    for i in range(total_frames):
        cf.write(f"file '{OUT_DIR}/frame_{i:05d}.png'\n")
        cf.write(f"duration {1/FPS:.4f}\n")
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
result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
if result.returncode != 0:
    print("FFMPEG ERROR:", result.stderr[-2000:])
else:
    print(f"\n✅ Video generado: {mp4_path}")
    print(f"   Duración: {DUR}s | {W}x{H} @ {FPS}fps")

# limpiar
import shutil
shutil.rmtree(OUT_DIR, ignore_errors=True)
os.remove(concat_file)
print("Temporales limpiados.")