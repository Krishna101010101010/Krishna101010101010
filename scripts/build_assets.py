#!/usr/bin/env python3
"""Generate the profile README's SVG assets in dark and light variants.

Edit the data below, then run:  python3 scripts/build_assets.py
Output goes to assets/<name>-dark.svg and assets/<name>-light.svg.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

SANS = "Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(bg="#0D1117", fg="#E6EDF3", sub="#9198A1", faint="#6E7681",
                 line="#262C36", card="#11161D", accent="#FF5A36", accent_soft="#FF5A3622", sheen="#FFB8A6"),
    "light": dict(bg="#FFFFFF", fg="#1F2328", sub="#59636E", faint="#818B98",
                  line="#E4E7EB", card="#FAFBFC", accent="#E03E1A", accent_soft="#E03E1A14", sheen="#FF7A55"),
}

# ---------------------------------------------------------------- content ----

NAME = "Krishna Shrivastava"
ROLE = "AI / ML Engineer"
TAGLINE = "LLM intelligence pipelines, computer vision and data systems that ship."
META = ["AI Engineer · xIoTz", "ML research · Ganpat University", "GenAI · Cyber intelligence"]

EXPERIENCE = [
    dict(dates=("SEP 2025", "PRESENT"), role="AI Engineer", org="xIoTz Private Limited · Bengaluru",
         points=["SOC AI platform across SOC, NOC, CSPM, EDR, NDR and vulnerability",
                 "workflows, with Gemini, Llama, DeepSeek and Ollama for investigation.",
                 "LLM security-reporting pipeline: KPI dashboards to executive PDFs.",
                 "OrgIntel360: PostgreSQL entity resolution and LLM extraction at scale."],
         metrics=[("95%", "less time per security report"), ("40M", "companies, platform coverage target")],
         current=True),
    dict(dates=("MAY 2025", "AUG 2025"), role="Machine Learning Research", org="Ganpat University · Mehsana",
         points=["Dual-branch Vision Transformer for guava and apple leaf disease",
                 "classification, with attention-based feature fusion.",
                 "Benchmarked against SVM, KNN, Random Forest and ResNet-50;",
                 "F1 above 0.98 across classes (PyTorch, timm)."],
         metrics=[("98.9%", "validation accuracy, guava"), ("97.0%", "validation accuracy, apple")]),
]

PROJECTS = [
    dict(slug="roadsense", n="01", kind="COMPUTER VISION", title="RoadSense",
         desc=["Real-time pothole detection and severity scoring",
               "with RT-DETR, trained on merged road datasets."],
         tags=["RT-DETR", "PyTorch", "OpenCV"]),
    dict(slug="samudrika", n="02", kind="GENERATIVE VISION", title="Samudrika", live=True,
         desc=["Underwater image enhancement for maritime security",
               "with CNN, GAN and U-Net; scored on PSNR, SSIM, UIQM."],
         tags=["PyTorch", "GAN", "U-Net"]),
    dict(slug="trainguard", n="03", kind="RAIL SECURITY", title="TrainGuard", live=True,
         desc=["Facial recognition on CCTV at railway entry points,",
               "matched to ticket records with boarding alerts."],
         tags=["ResNet", "TensorFlow", "OpenCV"]),
    dict(slug="surveillance", n="04", kind="VIDEO ANALYTICS", title="Smart Surveillance",
         desc=["Detection, multi-object tracking, face ROI and",
               "OCR in one pipeline with live analytics."],
         tags=["YOLO11", "ByteTrack", "Tesseract"]),
    dict(slug="fidera", n="05", kind="PRIVACY · LLM", title="Fidera",
         desc=["Document sharing that strips metadata before",
               "storage, with permission-aware AI on top."],
         tags=["FastAPI", "PostgreSQL", "MinIO"]),
    dict(slug="c2python", n="06", kind="COMPILERS", title="c2python",
         desc=["Zero-dependency C to Python compiler: lexer,",
               "recursive-descent parser, semantics, codegen."],
         tags=["Python", "AST", "Parsing"]),
]

STACK = [
    ("LANGUAGES", ["Python", "SQL", "PySpark", "JavaScript", "Shell"]),
    ("ML", ["PyTorch", "TensorFlow", "scikit-learn", "XGBoost", "Transformers"]),
    ("GENAI", ["RAG", "LangChain", "LlamaIndex", "Ollama", "Gemini", "Fine-tuning"]),
    ("VISION", ["OpenCV", "YOLO", "Vision Transformers", "U-Net", "ONNX Runtime"]),
    ("DATA · MLOPS", ["Databricks", "MLflow", "PostgreSQL", "Redis", "Elasticsearch", "FAISS"]),
    ("CLOUD", ["AWS", "Azure", "Cloudflare", "Docker", "Playwright"]),
]

SECTIONS = {"exp": ("01", "Experience"), "work": ("02", "Selected work"), "stack": ("03", "Toolkit"),
            "now": ("04", "Beyond code"), "contact": ("05", "Contact")}

NOW = [
    ("EDUCATION", "B.Tech CSE, AI & ML specialization · Sanskriti University, 2023–2027"),
    ("RECOGNITION", "Represented India, Harvard Undergraduate Foreign Policy Initiative 2021"),
    ("LEADERSHIP", "International Youth Leader, KECTIL USA · Technical Mentor, Galgotias University"),
    ("COMMUNITY", "Building an AI community at @MyNeural"),
]

# ---------------------------------------------------------------- helpers ----

def svg(w, h, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<style>.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}</style>'
            f'<rect width="{w}" height="{h}" fill="{t["bg"]}"/>{body}</svg>\n')

def text(x, y, s, size, fill, cls="s", weight=400, ls=0, anchor="start", extra=""):
    return (f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')

def mono_w(s, size, ls=0):
    return len(s) * (size * 0.6 + ls)

# ------------------------------------------------------------- animation ----

EASE = 'calcMode="spline" keyTimes="0;1" keySplines=".16 1 .3 1"'

def fadeup(content, delay, dy=14, dur=1.1):
    """Reveal content once on load: fade in while rising dy px."""
    return (f'<g opacity="0" transform="translate(0 {dy})">'
            f'<animate attributeName="opacity" from="0" to="1" begin="{delay}s" dur="{dur}s" fill="freeze" {EASE}/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 {dy}" to="0 0" '
            f'begin="{delay}s" dur="{dur}s" fill="freeze" {EASE}/>{content}</g>')

def draw_line(x, y, w, fill, delay, dur=1.4, h=1, opacity=1):
    """Horizontal rule that draws in from the left on load."""
    return (f'<rect x="{x}" y="{y}" width="0" height="{h}" fill="{fill}" opacity="{opacity}">'
            f'<animate attributeName="width" from="0" to="{w}" begin="{delay}s" dur="{dur}s" '
            f'fill="freeze" {EASE}/></rect>')

# ------------------------------------------------------------------ parts ----

def hero(t):
    W, H = 1000, 330
    b = [f'<defs><linearGradient id="sheen" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="260" y2="0">'
         f'<stop offset="0" stop-color="{t["fg"]}"/><stop offset=".5" stop-color="{t["sheen"]}"/>'
         f'<stop offset="1" stop-color="{t["fg"]}"/>'
         f'<animateTransform attributeName="gradientTransform" type="translate" values="-300 0;1000 0;1000 0" '
         f'keyTimes="0;.28;1" dur="9s" begin="1.4s" repeatCount="indefinite"/></linearGradient></defs>']
    b.append(fadeup(text(0, 40, ROLE.upper(), 13, t["accent"], "m", 600, 3), 0.1))
    b.append(fadeup(text(0, 118, NAME, 66, "url(#sheen)", weight=700, ls=-2.2), 0.25, 20))
    b.append(fadeup(text(0, 166, TAGLINE, 21, t["sub"]), 0.5))
    x, meta = 0, []
    for i, m in enumerate(META):
        if i:
            meta.append(f'<circle cx="{x + 12}" cy="226" r="2" fill="{t["accent"]}" opacity=".7"/>')
            x += 26
        meta.append(text(x, 231, m.upper(), 12, t["faint"], "m", 500, 1.2))
        x += mono_w(m, 12, 1.2)
    b.append(fadeup("".join(meta), 0.75))
    b.append(draw_line(0, 270, 1000, t["line"], 0.9, 1.8))
    b.append(f'<rect x="0" y="269.5" width="90" height="2" fill="{t["accent"]}" opacity="0">'
             f'<set attributeName="opacity" to="1" begin="1.6s"/>'
             f'<animate attributeName="x" values="0;910;0" dur="14s" begin="1.6s" repeatCount="indefinite" '
             f'calcMode="spline" keyTimes="0;.5;1" keySplines=".6 0 .4 1;.6 0 .4 1"/></rect>')

    # right: detection grid with a scan line and a tracking box
    gx, gy, step, n = 790, 22, 22, 10
    dots = []
    for r in range(n):
        for c in range(n):
            delay = ((r * 7 + c * 3) % 23) / 23 * 6
            dots.append(
                f'<circle cx="{gx + c * step}" cy="{gy + r * step}" r="1.6" fill="{t["faint"]}" opacity=".35">'
                f'<animate attributeName="opacity" values=".2;.75;.2" dur="6s" begin="-{delay:.2f}s" '
                f'repeatCount="indefinite"/></circle>')
    grid = "".join(dots)
    grid += (f'<rect x="{gx - 6}" y="{gy - 6}" width="{step * (n - 1) + 12}" height="1.5" fill="{t["accent"]}" opacity=".45">'
             f'<animate attributeName="y" values="{gy - 6};{gy + step * (n - 1) + 6};{gy - 6}" dur="7s" '
             f'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/></rect>')
    L, bw, bh = 14, 88, 66
    corners = (f'<path d="M0 {L}V0H{L}M{bw - L} 0H{bw}V{L}M{bw} {bh - L}V{bh}H{bw - L}M{L} {bh}H0V{bh - L}" '
               f'fill="none" stroke="{t["accent"]}" stroke-width="2"/>')
    grid += (
        f'<g><animateTransform attributeName="transform" type="translate" '
        f'values="{gx+22} {gy+30};{gx+96} {gy+92};{gx+44} {gy+120};{gx+22} {gy+30}" dur="12s" '
        f'calcMode="spline" keyTimes="0;.33;.66;1" keySplines=".5 0 .5 1;.5 0 .5 1;.5 0 .5 1" repeatCount="indefinite"/>'
        f'<rect width="{bw}" height="{bh}" fill="{t["accent_soft"]}">'
        f'<animate attributeName="opacity" values="1;.4;1" dur="2.4s" repeatCount="indefinite"/></rect>{corners}'
        f'<rect y="-20" width="70" height="16" fill="{t["accent"]}"/>'
        + text(6, -8, "object", 10, t["bg"], "m", 600, 0.5) + '</g>')
    b.append(fadeup(grid, 0.6, 0, 1.6))
    return svg(W, H, "".join(b), t)


def aurora(t, dark):
    """Generative gradient banner: drifting radial-gradient light, flow lines, film grain."""
    import math
    W, H = 1000, 240
    base = "#0B0710" if dark else "#FFF6F1"
    a = 1 if dark else .55                      # light theme: gentler colour
    blobs = [  # colour, radius, path of centres (x y), seconds per loop
        ("#FF5A36", 330, [(160, 60), (300, 170), (120, 200), (160, 60)], 26),
        ("#FF2E88", 300, [(520, 220), (640, 80), (430, 40), (520, 220)], 31),
        ("#7B3FF2", 340, [(860, 120), (720, 230), (930, 40), (860, 120)], 29),
        ("#FFB020", 230, [(380, 0), (260, 120), (480, 90), (380, 0)], 23),
    ]
    defs = [f'<clipPath id="card"><rect width="{W}" height="{H}" rx="14"/></clipPath>',
            '<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>'
            '<feColorMatrix type="saturate" values="0"/></filter>',
            f'<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{base}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{base}" stop-opacity="{.55 if dark else .35}"/></linearGradient>']
    body = [f'<rect width="{W}" height="{H}" fill="{base}"/>']
    for i, (c, r, path, dur) in enumerate(blobs):
        defs.append(f'<radialGradient id="g{i}"><stop offset="0" stop-color="{c}" stop-opacity="{.85 * a:.2f}"/>'
                    f'<stop offset=".45" stop-color="{c}" stop-opacity="{.35 * a:.2f}"/>'
                    f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
        pts = ";".join(f"{x} {y}" for x, y in path)
        body.append(f'<g><animateTransform attributeName="transform" type="translate" values="{pts}" dur="{dur}s" '
                    f'calcMode="spline" keyTimes="0;.33;.66;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1" '
                    f'repeatCount="indefinite"/><circle r="{r}" fill="url(#g{i})"/></g>')

    def flow(k, phase):
        y0 = 22 + k * 15
        pts = [f"{x} {y0 + 10 * math.sin(x / 140 + phase + k * .45) + 6 * math.sin(x / 61 - phase * 1.3 + k):.1f}"
               for x in range(0, W + 1, 20)]
        return "M" + " L".join(pts)
    line = "#FFFFFF" if dark else "#3A1A10"
    for k in range(14):
        frames = ";".join(flow(k, ph) for ph in (0, 2.1, 4.2, 6.283))
        body.append(f'<path d="{flow(k, 0)}" fill="none" stroke="{line}" stroke-width=".8" '
                    f'opacity="{(.16 if dark else .12) * (1 - abs(k - 6.5) / 9):.3f}">'
                    f'<animate attributeName="d" values="{frames}" dur="{18 + k % 5 * 2}s" '
                    f'calcMode="spline" keyTimes="0;.333;.666;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1" '
                    f'repeatCount="indefinite"/></path>')
    body.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="{.10 if dark else .07}"/>')
    body.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
    body.append(text(28, H - 24, "KRISHNA SHRIVASTAVA", 11, "#FFFFFF" if dark else "#3A1A10", "m", 600, 3,
                     extra='opacity=".7"'))
    body.append(text(W - 28, H - 24, "LLM · VISION · DATA", 11, "#FFFFFF" if dark else "#3A1A10", "m", 600, 3,
                     anchor="end", extra='opacity=".7"'))
    inner = f'<defs>{"".join(defs)}</defs><g clip-path="url(#card)">{"".join(body)}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<style>.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}</style>{inner}</svg>\n')


def header(key, t):
    n, label = SECTIONS[key]
    W, H = 1000, 70
    b = [fadeup(text(0, 42, n, 13, t["accent"], "m", 600, 1) +
                text(36, 42, label, 22, t["fg"], weight=650, ls=-0.4), 0.1, 10),
         draw_line(0, 62, 1000, t["line"], 0.2, 1.6),
         draw_line(0, 61.5, 36, t["accent"], 0.2, 0.8, 2)]
    return svg(W, H, "".join(b), t)


def card(p, t, idx):
    W, H = 490, 230
    i = int(p["n"]) - 1
    inner = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>',
             # light tracing the border; each card offset so they never move in sync
             f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="url(#trace)" '
             f'stroke-width="1.5" stroke-linecap="round" pathLength="100" stroke-dasharray="14 86">'
             f'<animate attributeName="stroke-dashoffset" from="100" to="0" dur="9s" begin="-{i * 1.5}s" '
             f'repeatCount="indefinite"/></rect>',
             text(26, 40, p["n"], 12, t["accent"], "m", 600, 1),
             text(54, 40, p["kind"], 11, t["faint"], "m", 500, 1.6),
             f'<g>{text(W - 26, 42, "↗", 20, t["sub"], anchor="end")}'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;3 -3;0 0" '
             f'keyTimes="0;.8;.9;1" dur="4s" begin="-{i * .6}s" repeatCount="indefinite"/></g>',
             text(26, 92, p["title"], 28, t["fg"], weight=700, ls=-0.6)]
    if p.get("live"):
        cx = 26 + mono_w(p["title"], 28) * 0.93 + 20
        inner.append(f'<circle cx="{cx}" cy="83" r="3.5" fill="none" stroke="#2EA043">'
                     f'<animate attributeName="r" values="3.5;10" dur="2s" repeatCount="indefinite"/>'
                     f'<animate attributeName="opacity" values=".8;0" dur="2s" repeatCount="indefinite"/></circle>')
        inner.append(f'<circle cx="{cx}" cy="83" r="3.5" fill="#2EA043"/>')
        inner.append(text(cx + 10, 87, "LIVE", 10, "#2EA043", "m", 600, 1.4))
    for j, line in enumerate(p["desc"]):
        inner.append(text(26, 128 + j * 22, line, 15, t["sub"]))
    x = 26
    for k, tag in enumerate(p["tags"]):
        w = mono_w(tag, 11, 0.4) + 20
        inner.append(fadeup(
            f'<rect x="{x}" y="184" width="{w:.0f}" height="24" rx="12" fill="none" stroke="{t["line"]}"/>'
            + text(x + w / 2, 200, tag, 11, t["sub"], "m", 500, 0.4, "middle"),
            0.5 + idx * 0.08 + k * 0.08, 6, 0.8))
        x += w + 8
    defs = (f'<defs><linearGradient id="trace" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["sheen"]}"/>'
            f'</linearGradient></defs>')
    return svg(W, H, defs + fadeup("".join(inner), 0.1 + idx * 0.08, 16), t)


def experience(t):
    W, BH, TL = 1000, 196, 150          # width, block height, timeline x
    H = BH * len(EXPERIENCE) + 4
    b = [f'<rect x="{TL}" y="12" width="1" height="0" fill="{t["line"]}">'
         f'<animate attributeName="height" from="0" to="{H - 40}" begin=".2s" dur="2s" fill="freeze" {EASE}/></rect>']
    for i, e in enumerate(EXPERIENCE):
        y0, d = 8 + i * BH, 0.2 + i * 0.35
        # timeline node
        node = f'<circle cx="{TL + .5}" cy="{y0 + 18}" r="5" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="2"/>'
        if e.get("current"):
            node += (f'<circle cx="{TL + .5}" cy="{y0 + 18}" r="5" fill="none" stroke="{t["accent"]}">'
                     f'<animate attributeName="r" values="5;14" dur="2.2s" repeatCount="indefinite"/>'
                     f'<animate attributeName="opacity" values=".8;0" dur="2.2s" repeatCount="indefinite"/></circle>'
                     f'<circle cx="{TL + .5}" cy="{y0 + 18}" r="2.5" fill="{t["accent"]}"/>')
        b.append(fadeup(node, d, 0, .6))
        left = (text(0, y0 + 23, e["dates"][0], 11, t["faint"], "m", 600, 1.6) +
                text(0, y0 + 41, "→ " + e["dates"][1], 11,
                     t["accent"] if e.get("current") else t["faint"], "m", 600, 1.6))
        mid = (text(180, y0 + 26, e["role"], 22, t["fg"], weight=700, ls=-0.4) +
               text(180, y0 + 50, e["org"].upper(), 11, t["faint"], "m", 500, 1.4))
        for j, line in enumerate(e["points"]):
            mid += text(180, y0 + 84 + j * 22, line, 14.5, t["sub"])
        b.append(fadeup(left + mid, d + .1))
        for k, (num, label) in enumerate(e["metrics"]):
            my = y0 + 34 + k * 78
            b.append(fadeup(text(1000, my, num, 34, t["accent"], weight=700, ls=-1, anchor="end") +
                            text(1000, my + 22, label, 12, t["sub"], anchor="end"), d + .3 + k * .15, 12))
            b.append(f'<rect x="1000" y="{my + 34}" width="0" height="1.5" fill="{t["accent"]}" opacity=".6">'
                     f'<animate attributeName="width" from="0" to="160" begin="{d + .6 + k * .15}s" dur="1.2s" fill="freeze" {EASE}/>'
                     f'<animate attributeName="x" from="1000" to="840" begin="{d + .6 + k * .15}s" dur="1.2s" fill="freeze" {EASE}/></rect>')
        if i < len(EXPERIENCE) - 1:
            b.append(draw_line(180, y0 + BH - 6, 820, t["line"], d + .5, 1.4, 1, .7))
    return svg(W, H, "".join(b), t)


def rows(data, t, label_w=170, row_h=46, sep="   ·   ", size=16):
    W = 1000
    H = row_h * len(data) + 10
    b = []
    for i, (label, items) in enumerate(data):
        y = 30 + i * row_h
        val = sep.join(items) if isinstance(items, list) else items
        b.append(fadeup(text(0, y, label, 11, t["faint"], "m", 600, 1.8) +
                        text(label_w, y + 1, val, size, t["fg"]), 0.15 + i * 0.12, 10))
        if i < len(data) - 1:
            b.append(draw_line(0, y + row_h / 2 + 3, 1000, t["line"], 0.3 + i * 0.12, 1.4, 1, .7))
    return svg(W, H, "".join(b), t)


BANNER = "LET'S TALK"
RAMP = " .:-=+*#%@"
COLS, ROWS = 118, 15                      # ASCII grid; cells are 7.2 x 12 px


def banner_field():
    """Render BANNER with a bold system font, soften it, and sample to a COLS x ROWS grid of 0..1."""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    fonts = ["/System/Library/Fonts/Supplemental/Arial Black.ttf",
             "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    font = next((ImageFont.truetype(f, 200) for f in fonts if Path(f).exists()), None)
    assert font, "no bold font found; add one to the list above"
    l, t_, r, b_ = font.getbbox(BANNER)
    img = Image.new("L", (r - l + 80, b_ - t_ + 80))
    ImageDraw.Draw(img).text((40 - l, 40 - t_), BANNER, fill=255, font=font)
    img = img.filter(ImageFilter.GaussianBlur(9)).resize((COLS, ROWS), Image.LANCZOS)
    px = img.load()
    return [[min(1.0, px[c, r] / 230) ** 1.3 for c in range(COLS)] for r in range(ROWS)]


def ascii_frames(steps=8, seed=7):
    """Diffusion-style frames: x_t = (1-p)*clean + p*noise, from pure noise (p=1) to clean (p=0)."""
    import random
    rnd = random.Random(seed)
    clean, out = banner_field(), []
    for k in range(steps):
        p = (1 - k / (steps - 1)) ** 1.4
        rows = []
        for r in range(ROWS):
            line = ""
            for c in range(COLS):
                v = (1 - p) * clean[r][c] + p * rnd.random() ** 1.8
                line += RAMP[min(len(RAMP) - 1, int(v * len(RAMP)))]
            rows.append(line)
        out.append(rows)
    return out


TERMINAL = [
    ("$ ", "whoami"),
    ("", "Krishna Shrivastava · AI / ML Engineer · Bengaluru, India"),
    ("$ ", "cat contact.txt"),
    ("", "  linkedin    in/krishna-srivastava-the-achiever"),
    ("", "  x           @KrishnaShrivast"),
    ("", "  email       krishna.foundersclub@gmail.com"),
    ("", "  community   github.com/MyNeural"),
]


def contact(t):
    W, H, CW, LH = 1000, 574, 7.2, 12
    frames = ascii_frames()
    b = [f'<defs><linearGradient id="ascii" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["sheen"]}"/></linearGradient></defs>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>',
         f'<rect x=".5" y="40" width="{W-1}" height="1" fill="{t["line"]}"/>']
    for k, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        b.append(f'<circle cx="{24 + k * 20}" cy="20.5" r="6" fill="{c}" opacity=".85"/>')
    b.append(text(W / 2, 25, "~/contact — zsh", 12, t["faint"], "m", 500, 0.5, "middle"))
    # banner denoises from noise to text every CYCLE seconds; one frame visible at a time.
    # textLength pins each row so columns hold even if the viewer's mono font differs
    x0, CYCLE, S0, FD = (W - COLS * CW) / 2, 12, .4, .24
    last = len(frames) - 1
    for k, rows in enumerate(frames):
        on, off = S0 + k * FD, S0 + (k + 1) * FD
        if k == 0:
            vals, kt = "1;0", f"0;{off / CYCLE:.4f}"
        elif k == last:
            vals, kt = "0;1", f"0;{on / CYCLE:.4f}"
        else:
            vals, kt = "0;1;0", f"0;{on / CYCLE:.4f};{off / CYCLE:.4f}"
        body = "".join(
            f'<text class="m" x="{x0}" y="{72 + r * LH}" font-size="12" fill="url(#ascii)" xml:space="preserve" '
            f'textLength="{COLS * CW}" lengthAdjust="spacingAndGlyphs">{escape(row)}</text>' for r, row in enumerate(rows))
        label = (f"sampling · step {k + 1}/{len(frames)} · t={int(999 * (1 - k / last)):03d}"
                 if k < last else f"sample ready · step {len(frames)}/{len(frames)} · t=000")
        body += text(W / 2, 72 + ROWS * LH + 22, label, 11, t["faint"], "m", 500, 1.4, "middle")
        b.append(f'<g opacity="{1 if k == 0 else 0}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" '
                 f'dur="{CYCLE}s" calcMode="discrete" repeatCount="indefinite"/>{body}</g>')
    # terminal lines type in one after another
    y, start, clips = 330, 2.4, []
    for i, (prompt, body) in enumerate(TERMINAL):
        full = prompt + body
        w = len(full) * 8.4 + 4
        dur = max(0.25, len(full) * 0.025) if prompt else 0.35
        clips.append(f'<clipPath id="c{i}"><rect x="40" y="{y - 16}" height="22" width="0">'
                     f'<animate attributeName="width" from="0" to="{w}" begin="{start:.2f}s" dur="{dur:.2f}s" '
                     f'fill="freeze"/></rect></clipPath>')
        line = (text(40, y, prompt, 14, t["accent"], "m", 700) if prompt else "")
        if prompt:
            line += text(40 + len(prompt) * 8.4, y, body, 14, t["fg"], "m", 500)
        elif body.startswith("  "):
            key, val = body.split(None, 1)
            line += text(40 + 2 * 8.4, y, key, 14, t["faint"], "m", 500)
            line += text(40 + 14 * 8.4, y, val, 14, t["fg"], "m", 500)
        else:
            line += text(40, y, body, 14, t["sub"], "m", 500)
        b.append(f'<g clip-path="url(#c{i})">{line}</g>')
        start += dur + (0.35 if prompt else 0.12)
        y += 28 if i in (1,) else 26
    b.insert(0, "<defs>" + "".join(clips) + "</defs>")
    # final prompt with a blinking cursor
    b.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{start:.2f}s"/>'
             + text(40, y + 6, "$", 14, t["accent"], "m", 700) +
             f'<rect x="{40 + 2 * 8.4}" y="{y - 8}" width="8.4" height="17" fill="{t["fg"]}">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" '
             f'repeatCount="indefinite"/></rect></g>')
    return svg(W, H, "".join(b), t)


# ------------------------------------------------------------------ build ----

def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        files = {"aurora": aurora(t, name == "dark"), "hero": hero(t), "experience": experience(t), "stack": rows(STACK, t), "now": rows(NOW, t), "contact": contact(t)}
        for key in SECTIONS:
            files[f"h-{key}"] = header(key, t)
        for p in PROJECTS:
            files[f"p-{p['slug']}"] = card(p, t, PROJECTS.index(p))
        for f, content in files.items():
            (OUT / f"{f}-{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(list(OUT.glob('*-dark.svg'))) * 2} files to {OUT}")


if __name__ == "__main__":
    main()
