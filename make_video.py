from PIL import Image, ImageDraw, ImageFont
import os, subprocess, shutil

W, H = 1080, 1920
BG    = (15, 23, 42)
GOLD  = (251, 191, 36)
WHITE = (226, 232, 240)
GREEN = (16, 185, 129)
BLUE  = (56, 189, 248)
RED   = (239, 68, 68)
PURP  = (167, 139, 255)
AMBER = (217, 119, 6)
GRAY  = (148, 163, 184)

F_BOLD = "C:/Windows/Fonts/arialbd.ttf"
F_REG  = "C:/Windows/Fonts/arial.ttf"

def fnt(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

def ctr(draw, y, t, f, c=WHITE):
    bb = draw.textbbox((0, 0), t, font=f)
    w = bb[2] - bb[0]
    draw.text(((W - w) / 2, y), t, font=f, fill=c)

slides = []

# ---- Slide 1 : Titulo ----
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
ctr(d, H // 2 + 130, "FlyBrain-Brew", fnt(F_BOLD, 62), GOLD)
ctr(d, H // 2 + 45, "Inteligencia de Fermentacion", fnt(F_REG, 30), WHITE)
ctr(d, H // 2 - 35, "CORFO Semilla Inicia 2026", fnt(F_REG, 22), GRAY)
ctr(d, H - 220, "Oscar Bastias", fnt(F_BOLD, 26), BLUE)
ctr(d, H - 175, "Cerveza Baco", fnt(F_REG, 22), GRAY)
slides.append(img)

# ---- Slide 2 : Problema ----
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
ctr(d, H - 130, "El Problema", fnt(F_BOLD, 40), RED)
probs = [
    "Fermentacion no lineal",
    "PID no se adapta al mosto",
    "Off-flavors por desviacion",
    "Perdida de batches completos",
    "Sin datos historicos",
]
y = H - 300
for p in probs:
    ctr(d, y, "- " + p, fnt(F_REG, 24), WHITE)
    y += 105
slides.append(img)

# ---- Slide 3 : Solucion ----
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
ctr(d, H - 130, "La Solucion", fnt(F_BOLD, 40), GREEN)
ctr(d, H - 190, "FlyBrain-Brew", fnt(F_BOLD, 28), GOLD)
feats = [
    "LNN inspirada en Drosophila (FlyWire)",
    "ESP32-S3 + sensores IoT",
    "Dashboard Loki / Grafana",
    "Alertas automaticas",
    "Prediccion de perfil",
]
y = H - 300
for f_ in feats:
    ctr(d, y, "+ " + f_, fnt(F_REG, 23), WHITE)
    y += 105
slides.append(img)

# ---- Slide 4 : Datos verificados ----
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
ctr(d, H - 130, "Datos Verificados", fnt(F_BOLD, 38), BLUE)
ctr(d, H - 190, "300 batches simulados", fnt(F_REG, 22), GRAY)

# grafico SG
cx, cy, cw, ch = 70, int(H * 0.50), W - 140, int(H * 0.16)
d.rectangle([cx, cy, cx + cw, cy + ch], fill=(30, 41, 59))
import math
pts = []
for i in range(240):
    t = i / 23.9
    sg = 1.053 - 0.043 / (1 + math.exp(-0.22 * (t - 1) * 24)) if t > 0 else 1.053
    x = cx + (i / 239.0) * cw
    yy = cy + ch - ((sg - 1.010) / 0.043) * ch
    yy = max(cy + 4, min(cy + ch - 4, yy))
    pts.append((x, yy))
for i in range(len(pts) - 1):
    d.line([pts[i], pts[i + 1]], fill=BLUE, width=4)
ctr(d, cy + ch + 18, "SG: 1.053 -> 1.010", fnt(F_BOLD, 24), WHITE)

# grafico CO2
cy2 = int(H * 0.20)
d.rectangle([cx, cy2, cx + cw, cy2 + ch], fill=(30, 41, 59))
pts2 = []
for i in range(240):
    t = i / 23.9
    co2 = 5 + 40 * math.exp(-0.5 * ((t - 4) / 1.2) ** 2)
    x = cx + (i / 239.0) * cw
    yy = cy2 + ch - (co2 / 50.0) * ch
    yy = max(cy2 + 4, min(cy2 + ch - 4, yy))
    pts2.append((x, yy))
for i in range(len(pts2) - 1):
    d.line([pts2[i], pts2[i + 1]], fill=PURP, width=4)
ctr(d, cy2 + ch + 18, "CO2: pico ~45 mg/L/h", fnt(F_BOLD, 24), WHITE)

ctr(d, cy + ch + 80, "pH: 5.2 -> 4.1", fnt(F_BOLD, 26), GREEN)
ctr(d, cy + ch + 130, "Temp: pico exotermico +2.5 C", fnt(F_BOLD, 24), AMBER)
slides.append(img)

# ---- Slide 5 : Stack / Ask ----
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
ctr(d, H - 130, "Stack & Equipo", fnt(F_BOLD, 40), GOLD)
items = [
    ("ESP32-S3  ($312 BOM)", WHITE),
    ("Node.js 22 + Loki / Grafana", WHITE),
    ("Oscar Bastias - Embedded", WHITE),
    ("Cerveza Baco - Negocio", WHITE),
    ("Ask: $15M CLP CORFO", GOLD),
]
y = H - 300
for it, c in items:
    ctr(d, y, it, fnt(F_REG, 23), c)
    y += 103
ctr(d, H - 790, "info@cervezabaco.cl", fnt(F_REG, 22), GRAY)
ctr(d, H - 745, "+56 9 7531 1658", fnt(F_REG, 22), GRAY)
slides.append(img)

# ---- Render frames ----
FRAMES_PER_SLIDE = 120   # 8 s a 15 fps
os.makedirs("vidframes", exist_ok=True)
for f in os.listdir("vidframes"):
    os.remove(os.path.join("vidframes", f))

n = 0
for s in slides:
    for _ in range(FRAMES_PER_SLIDE):
        s.save("vidframes/%05d.png" % n)
        n += 1

with open("concat.txt", "w") as cf:
    for i in range(n):
        cf.write("file 'vidframes/%05d.png'\n" % i)
        cf.write("duration 0.066667\n")
    cf.write("file 'vidframes/%05d.png'\n" % (n - 1))

if os.path.exists("flybrain_pitch_40s.mp4"):
    os.remove("flybrain_pitch_40s.mp4")

cmd = [
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast",
    "-crf", "24", "-movflags", "+faststart", "-r", "15",
    "flybrain_pitch_40s.mp4",
]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
if r.returncode != 0:
    print("FFMPEG ERROR:")
    print(r.stderr[-1200:])
else:
    size = os.path.getsize("flybrain_pitch_40s.mp4")
    print("OK video generado")
    print("  frames:", n)
    print("  bytes :", size)
    print("  ruta  :", os.path.abspath("flybrain_pitch_40s.mp4"))

shutil.rmtree("vidframes", ignore_errors=True)
if os.path.exists("concat.txt"):
    os.remove("concat.txt")
