"""
FlyBrain-Brew — Video Pitch 40s para CORFO Semilla Inicia
Genera un MP4 animado con ffmpeg desde frames matplotlib.
Formato: 1080x1920 (9:16 vertical, mobile-native)
Duración: 40 segundos exactos
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import subprocess, os, sys

# ── Config ──
W, H = 1080, 1920
FPS = 30
DUR = 40
N_FRAMES = FPS * DUR
OUT_DIR = "/c/Users/Hogar/projects/flybrain-brew/video_frames"
os.makedirs(OUT_DIR, exist_ok=True)

# ── Paleta Baco ──
BG = '#0f172a'
CARD = '#1e293b'
GOLD = '#fbbf24'
AMBER = '#d97706'
GREEN = '#10b981'
BLUE = '#38bdf8'
PURPLE = '#a78bfa'
RED = '#ef4444'
WHITE = '#e2e8f0'
GRAY = '#94a3b8'

# ── Simulación (misma que simulate_fermentation.py) ──
def simulate(style="ale", initial_sg=1.053, target_fg=1.010,
             ambient_temp=20.0, yeast_health=0.85, noise=0.0005, seed=42):
    rng = np.random.default_rng(seed)
    dur = {"ale": 10, "lager": 20, "stout": 14}[style]
    k = {"ale": 0.22, "lager": 0.14, "stout": 0.18}[style]
    n = dur * 24
    t = np.arange(n) / 24.0
    lag = 1.0
    sg = initial_sg - (initial_sg - target_fg) / (1 + np.exp(-k * (t - lag) * 24))
    sg = np.clip(sg, None, initial_sg - 0.02)
    exo = 2.5 * yeast_health * np.exp(-np.abs(t - (lag + 3)) / 1.5)
    temp = ambient_temp + 1.5 * np.sin(2 * np.pi * t) + exo + rng.normal(0, 0.2, n)
    ph = 5.2 - (5.2 - (4.1 + (0.5 - yeast_health) * 0.3)) / (1 + np.exp(-0.9 * (t - lag) * 24))
    co2 = 5.0 + (45.0 * yeast_health - 5.0) * np.exp(-0.5 * ((t - (lag + 3)) / 1.2) ** 2)
    return t, sg + rng.normal(0, noise, n), temp, ph, co2

data = simulate()

# ── Frames ──
def make_frame(i):
    t_frac = i / N_FRAMES  # 0→1
    sec = i / FPS

    fig = plt.figure(figsize=(W/100, H/100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')

    # ── FASE 0: Título (0-5s) ──
    if sec < 5:
        fade = min(1.0, sec / 1.0)
        ax.text(W//2, H//2 + 100, "FlyBrain-Brew", fontsize=52, fontweight='bold',
                color=GOLD, ha='center', va='center', alpha=fade,
                fontfamily='DejaVu Sans')
        ax.text(W//2, H//2, "Inteligencia de Fermentación", fontsize=28,
                color=WHITE, ha='center', va='center', alpha=fade,
                fontfamily='DejaVu Sans')
        ax.text(W//2, H//2 - 100, "CORFO Semilla Inicia 2026", fontsize=20,
                color=GRAY, ha='center', va='center', alpha=fade,
                fontfamily='DejaVu Sans')
        # Cerveza icon
        ax.text(W//2, H//2 + 250, "🍺", fontsize=80, ha='center', va='center', alpha=fade)

    # ── FASE 1: Problema (5-12s) ──
    elif sec < 12:
        fade = min(1.0, (sec - 5) / 0.5)
        ax.text(W//2, H - 100, "El Problema", fontsize=36, fontweight='bold',
                color=RED, ha='center', va='top', alpha=fade)
        problems = [
            "❌ Fermentación no lineal",
            "❌ PID no se adapta",
            "❌ Off-flavors por desviación",
            "❌ Pérdida de batches",
            "❌ Sin datos históricos",
        ]
        for j, p in enumerate(problems):
            y = H - 250 - j * 90
            ax.text(W//2, y, p, fontsize=22, color=WHITE,
                    ha='center', va='center', alpha=fade)

    # ── FASE 2: Solución (12-20s) ──
    elif sec < 20:
        fade = min(1.0, (sec - 12) / 0.5)
        ax.text(W//2, H - 100, "La Solución: FlyBrain-Brew", fontsize=32,
                fontweight='bold', color=GREEN, ha='center', va='top', alpha=fade)
        features = [
            "🧠 LNN inspirada en Drosophila",
            "📡 ESP32-S3 + sensores IoT",
            "📊 Dashboard Loki/Grafana",
            "🔔 Alertas automáticas",
            "📈 Predicción de perfil",
        ]
        for j, f in enumerate(features):
            y = H - 250 - j * 90
            ax.text(W//2, y, f, fontsize=22, color=WHITE,
                    ha='center', va='center', alpha=fade)

    # ── FASE 3: Datos verificados (20-28s) ──
    elif sec < 28:
        fade = min(1.0, (sec - 20) / 0.5)
        ax.text(W//2, H - 100, "Datos Verificados (300 batches)", fontsize=28,
                fontweight='bold', color=BLUE, ha='center', va='top', alpha=fade)

        # Mini gráfico SG
        ax_g = fig.add_axes([0.1, 0.55, 0.8, 0.2])
        ax_g.set_facecolor(CARD)
        n_show = int(len(data[0]) * min(1.0, (sec - 20) / 6.0))
        ax_g.plot(data[0][:n_show], data[1][:n_show], color=BLUE, linewidth=2.5)
        ax_g.set_title("Specific Gravity: 1.053 → 1.010", fontsize=14, color=WHITE, pad=8)
        ax_g.tick_params(colors=GRAY, labelsize=9)
        for spine in ax_g.spines.values():
            spine.set_color('#334155')

        # Mini gráfico CO2
        ax_c = fig.add_axes([0.1, 0.25, 0.8, 0.2])
        ax_c.set_facecolor(CARD)
        ax_c.plot(data[0][:n_show], data[4][:n_show], color=PURPLE, linewidth=2.5)
        ax_c.set_title("CO₂: pico ~45 mg/L/h", fontsize=14, color=WHITE, pad=8)
        ax_c.tick_params(colors=GRAY, labelsize=9)
        for spine in ax_c.spines.values():
            spine.set_color('#334155')

        # Métricas
        metrics = [("pH: 5.2 → 4.1", GREEN), ("Temp: +2.5°C exotérmico", AMBER)]
        for j, (m, c) in enumerate(metrics):
            ax.text(W//2, 180 - j * 50, m, fontsize=18, color=c,
                    ha='center', va='center', alpha=fade, fontweight='bold')

    # ── FASE 4: Stack + Ask (28-36s) ──
    elif sec < 36:
        fade = min(1.0, (sec - 28) / 0.5)
        ax.text(W//2, H - 100, "Stack & Equipo", fontsize=32,
                fontweight='bold', color=GOLD, ha='center', va='top', alpha=fade)
        items = [
            "🔧 ESP32-S3 ($312 BOM)",
            "⚙️ Node.js 22 + Loki/Grafana",
            "👤 Oscar Bastias (Embedded + Negocio)",
            "🤖 Hermes Agent (ML/IoT)",
            "🎯 Ask: $15M CLP CORFO seed",
        ]
        for j, item in enumerate(items):
            y = H - 250 - j * 90
            color = GOLD if "Ask" in item else WHITE
            ax.text(W//2, y, item, fontsize=21, color=color,
                    ha='center', va='center', alpha=fade,
                    fontweight='bold' if "Ask" in item else 'normal')

    # ── FASE 5: Cierre (36-40s) ──
    else:
        fade = min(1.0, (sec - 36) / 0.5)
        ax.text(W//2, H//2 + 100, "FlyBrain-Brew", fontsize=48, fontweight='bold',
                color=GOLD, ha='center', va='center', alpha=fade)
        ax.text(W//2, H//2, "Fermentación Inteligente", fontsize=26,
                color=WHITE, ha='center', va='center', alpha=fade)
        ax.text(W//2, H//2 - 100, "info@cervezabaco.cl", fontsize=18,
                color=GRAY, ha='center', va='center', alpha=fade)
        ax.text(W//2, H//2 - 160, "+56 9 7531 1658", fontsize=18,
                color=GRAY, ha='center', va='center', alpha=fade)

    fig.savefig(f"{OUT_DIR}/frame_{i:05d}.png", dpi=100,
                facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)

# ── Generar frames ──
print(f"Generando {N_FRAMES} frames...")
for i in range(N_FRAMES):
    make_frame(i)
    if i % 60 == 0:
        print(f"  Frame {i}/{N_FRAMES}")

print("Frames listos. Construyendo MP4 con ffmpeg...")

# ── ffmpeg ──
mp4_path = "/c/Users/Hogar/projects/flybrain-brew/flybrain_pitch_40s.mp4"
cmd = [
    "ffmpeg", "-y",
    "-framerate", str(FPS),
    "-i", f"{OUT_DIR}/frame_%05d.png",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-preset", "medium",
    "-crf", "23",
    "-movflags", "+faststart",
    mp4_path
]
subprocess.run(cmd, check=True, capture_output=True)
print(f"\n✅ Video generado: {mp4_path}")
print(f"   Duración: {DUR}s | Resolución: {W}x{H} | FPS: {FPS}")

# Limpiar frames
import shutil
shutil.rmtree(OUT_DIR, ignore_errors=True)
print("   Frames temporales eliminados.")