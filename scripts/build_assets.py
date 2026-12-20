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
                 line="#262C36", card="#11161D", accent="#FF5A36", accent_soft="#FF5A3622"),
    "light": dict(bg="#FFFFFF", fg="#1F2328", sub="#59636E", faint="#818B98",
                  line="#E4E7EB", card="#FAFBFC", accent="#E03E1A", accent_soft="#E03E1A14"),
}

# ---------------------------------------------------------------- content ----

NAME = "Krishna Shrivastava"
ROLE = "AI / ML Engineer"
TAGLINE = "Computer vision and LLM systems, from research paper to running product."
META = ["xIoTz", "ML research, Ganpat University", "@MyNeural community", "Bengaluru"]

PROJECTS = [
    dict(slug="roadsense", n="01", kind="COMPUTER VISION", title="RoadSense",
         desc=["Real-time pothole detection and severity scoring",
               "with RT-DETR, trained on merged road datasets."],
         tags=["RT-DETR", "PyTorch", "OpenCV"]),
    dict(slug="samudrika", n="02", kind="GENERATIVE VISION", title="Samudrika", live=True,
         desc=["Underwater image restoration with FUnIE-GAN,",
               "scored on PSNR, SSIM and UIQM."],
         tags=["PyTorch", "GAN", "Next.js"]),
    dict(slug="fidera", n="03", kind="PRIVACY · LLM", title="Fidera",
         desc=["Document sharing that strips metadata before",
               "storage, with permission-aware AI on top."],
         tags=["FastAPI", "PostgreSQL", "MinIO"]),
    dict(slug="surveillance", n="04", kind="VIDEO ANALYTICS", title="Smart Surveillance",
         desc=["Detection, multi-object tracking, face ROI and",
               "OCR in one pipeline with live analytics."],
         tags=["YOLO11", "ByteTrack", "Tesseract"]),
    dict(slug="c2python", n="05", kind="COMPILERS", title="c2python",
         desc=["Zero-dependency C to Python compiler: lexer,",
               "recursive-descent parser, semantics, codegen."],
         tags=["Python", "AST", "Parsing"]),
    dict(slug="aerovision", n="06", kind="AR · EDGE", title="AeroVision",
         desc=["Offline-first AR assistant for aircraft inspection",
               "with assistive vision and remote experts."],
         tags=["TypeScript", "AR", "Offline-first"]),
]

STACK = [
    ("LANGUAGES", ["Python", "C / C++", "TypeScript", "SQL"]),
    ("ML", ["PyTorch", "TensorFlow", "scikit-learn", "Ultralytics", "OpenCV"]),
    ("LLM", ["RAG", "Fine-tuning", "Ollama", "Multimodal models"]),
    ("SYSTEMS", ["FastAPI", "Node.js", "Next.js", "PostgreSQL", "MongoDB", "Docker"]),
    ("CLOUD", ["AWS", "GCP", "Linux", "Git"]),
]

SECTIONS = {"work": ("01", "Selected work"), "stack": ("02", "Toolkit"),
            "now": ("03", "Now"), "contact": ("04", "Contact")}

NOW = [
    ("RESEARCH", "Reinforcement learning and multimodal LLMs"),
    ("BUILDING", "Grace: gesture and voice control engine"),
    ("OPEN TO", "AI engineering, ML research, RAG and fine-tuning work"),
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

# ------------------------------------------------------------------ parts ----

def hero(t):
    W, H = 1000, 330
    b = []
    b.append(text(0, 40, ROLE.upper(), 13, t["accent"], "m", 600, 3))
    b.append(text(0, 118, NAME, 66, t["fg"], weight=700, ls=-2.2))
    b.append(text(0, 166, TAGLINE, 21, t["sub"]))
    # meta row
    x = 0
    for i, m in enumerate(META):
        if i:
            b.append(f'<circle cx="{x + 12}" cy="{226}" r="2" fill="{t["faint"]}"/>')
            x += 26
        b.append(text(x, 231, m.upper(), 12, t["faint"], "m", 500, 1.2))
        x += mono_w(m, 12, 1.2)
    b.append(f'<rect x="0" y="270" width="1000" height="1" fill="{t["line"]}"/>')
    b.append(f'<rect x="0" y="269.5" width="90" height="2" fill="{t["accent"]}">'
             f'<animate attributeName="x" values="0;910;0" dur="14s" repeatCount="indefinite" '
             f'calcMode="spline" keySplines=".6 0 .4 1;.6 0 .4 1"/></rect>')

    # right: detection-grid motif
    gx, gy, step, n = 790, 22, 22, 10
    dots = []
    for r in range(n):
        for c in range(n):
            delay = ((r * 7 + c * 3) % 23) / 23 * 6
            dots.append(
                f'<circle cx="{gx + c * step}" cy="{gy + r * step}" r="1.6" fill="{t["faint"]}" opacity=".35">'
                f'<animate attributeName="opacity" values=".2;.75;.2" dur="6s" begin="-{delay:.2f}s" '
                f'repeatCount="indefinite"/></circle>')
    b.append("".join(dots))
    # moving bounding box with corner brackets
    L = 14
    corners = (f'<path d="M0 {L}V0H{L}M{{w}} 0H{{W}}V{L}M{{W}} {{h}}V{{H}}H{{w}}M{L} {{H}}H0V{{h}}" '
               f'fill="none" stroke="{t["accent"]}" stroke-width="2"/>')
    bw, bh = 88, 66
    c = corners.format(w=bw - L, W=bw, h=bh - L, H=bh)
    b.append(
        f'<g><animateTransform attributeName="transform" type="translate" '
        f'values="{gx+22} {gy+30};{gx+96} {gy+92};{gx+44} {gy+120};{gx+22} {gy+30}" dur="12s" '
        f'calcMode="spline" keySplines=".5 0 .5 1;.5 0 .5 1;.5 0 .5 1" repeatCount="indefinite"/>'
        f'<rect width="{bw}" height="{bh}" fill="{t["accent_soft"]}"/>{c}'
        f'<rect y="-20" width="70" height="16" fill="{t["accent"]}"/>'
        + text(6, -8, "object", 10, t["bg"], "m", 600, 0.5) +
        '</g>')
    return svg(W, H, "".join(b), t)


def header(key, t):
    n, label = SECTIONS[key]
    W, H = 1000, 70
    b = [text(0, 42, n, 13, t["accent"], "m", 600, 1),
         text(36, 42, label, 22, t["fg"], weight=650, ls=-0.4),
         f'<rect x="0" y="62" width="1000" height="1" fill="{t["line"]}"/>']
    return svg(W, H, "".join(b), t)


def card(p, t):
    W, H = 490, 230
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>',
         text(26, 40, p["n"], 12, t["accent"], "m", 600, 1),
         text(54, 40, p["kind"], 11, t["faint"], "m", 500, 1.6),
         text(W - 26, 42, "↗", 20, t["sub"], anchor="end"),
         text(26, 92, p["title"], 28, t["fg"], weight=700, ls=-0.6)]
    if p.get("live"):
        tw = mono_w(p["title"], 28) * 0.93 + 14  # rough sans width
        b.append(f'<circle cx="{26 + tw + 6}" cy="83" r="3.5" fill="#2EA043"/>')
        b.append(text(26 + tw + 16, 87, "LIVE", 10, "#2EA043", "m", 600, 1.4))
    for i, line in enumerate(p["desc"]):
        b.append(text(26, 128 + i * 22, line, 15, t["sub"]))
    x = 26
    for tag in p["tags"]:
        w = mono_w(tag, 11, 0.4) + 20
        b.append(f'<rect x="{x}" y="184" width="{w:.0f}" height="24" rx="12" fill="none" stroke="{t["line"]}"/>')
        b.append(text(x + w / 2, 200, tag, 11, t["sub"], "m", 500, 0.4, "middle"))
        x += w + 8
    return svg(W, H, "".join(b), t)


def rows(data, t, label_w=170, row_h=46, sep="   ·   ", size=16):
    W = 1000
    H = row_h * len(data) + 10
    b = []
    for i, (label, items) in enumerate(data):
        y = 30 + i * row_h
        b.append(text(0, y, label, 11, t["faint"], "m", 600, 1.8))
        val = sep.join(items) if isinstance(items, list) else items
        b.append(text(label_w, y + 1, val, size, t["fg"]))
        if i < len(data) - 1:
            b.append(f'<rect x="0" y="{y + row_h / 2 + 3}" width="1000" height="1" fill="{t["line"]}" opacity=".7"/>')
    return svg(W, H, "".join(b), t)

# ------------------------------------------------------------------ build ----

def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        files = {"hero": hero(t), "stack": rows(STACK, t), "now": rows(NOW, t)}
        for key in SECTIONS:
            files[f"h-{key}"] = header(key, t)
        for p in PROJECTS:
            files[f"p-{p['slug']}"] = card(p, t)
        for f, content in files.items():
            (OUT / f"{f}-{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(list(OUT.glob('*-dark.svg'))) * 2} files to {OUT}")


if __name__ == "__main__":
    main()
