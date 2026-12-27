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

# attention heads over the tagline: (label, [(from word, to word, weight), ...])
HEADS = [("L12 · H3", [(0, 1, .95), (0, 2, .6), (1, 2, .75), (7, 9, .8)]),
         ("L12 · H7", [(3, 4, .95), (6, 7, .9), (4, 7, .5), (2, 7, .6)]),
         ("L14 · H1", [(9, 0, .55), (9, 7, .75), (8, 7, .85), (5, 6, .45)])]


def attention_tagline(t, y, size=21):
    """Tagline set word by word, with transformer-style attention arcs cycling through HEADS."""
    from PIL import ImageFont
    fonts = ["/System/Library/Fonts/SFNS.ttf", "/System/Library/Fonts/Helvetica.ttc",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    font = next((ImageFont.truetype(f, size) for f in fonts if Path(f).exists()), None)
    measure = font.getlength if font else (lambda w: len(w) * size * .5)
    words, x, pos = TAGLINE.split(), 0.0, []
    for w in words:
        pos.append((x, measure(w)))
        x += measure(w) + measure(" ")
    end = x - measure(" ")
    centre = [px + pw / 2 for px, pw in pos]
    C, SLOT = 9, 3
    yb = y - 22
    # textLength pins each word to its measured width, so gaps hold in any viewer font
    fit = lambda i: f'textLength="{pos[i][1]:.1f}" lengthAdjust="spacing"'
    out = [text(px, y, w, size, t["sub"], extra=fit(i)) for i, (w, (px, _)) in enumerate(zip(words, pos))]
    for h, (label, pairs) in enumerate(HEADS):
        a, b = h * SLOT + .2, h * SLOT + 2.2  # b + 0.7 ramp must end inside C
        lit = sorted({i for p in pairs for i in p[:2]})
        out += [f'<g opacity="0">{cyc("opacity", 0, 1, a, b, C, .3)}{text(pos[i][0], y, words[i], size, t["fg"], extra=fit(i))}</g>' for i in lit]
        for i, j, wt in pairs:
            x1, x2 = centre[i], centre[j]
            hgt = min(46, 10 + abs(x2 - x1) * .1)
            out.append(f'<path d="M{x1:.1f} {yb}Q{(x1 + x2) / 2:.1f} {yb - 2 * hgt:.1f} {x2:.1f} {yb}" fill="none" '
                       f'stroke="{t["accent"]}" stroke-width="{.8 + 1.6 * wt:.2f}" stroke-linecap="round" '
                       f'pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0">'
                       f'{cyc("stroke-dashoffset", 1, 0, a, b, C, .7)}{cyc("opacity", 0, wt, a, b, C, .3)}</path>')
            for xx in (x1, x2):
                out.append(f'<circle cx="{xx:.1f}" cy="{yb}" r="2.2" fill="{t["accent"]}" opacity="0">'
                           f'{cyc("opacity", 0, 1, a, b, C, .3)}</circle>')
        out.append(f'<g opacity="0">{cyc("opacity", 0, 1, a, b, C, .3)}'
                   + text(end, yb - 34, f"ATTN · {label}", 9, t["faint"], "m", 700, 1.4, "end") + '</g>')
    return "".join(out)


def hero(t):
    W, H = 1000, 378
    b = [f'<defs><linearGradient id="sheen" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="260" y2="0">'
         f'<stop offset="0" stop-color="{t["fg"]}"/><stop offset=".5" stop-color="{t["sheen"]}"/>'
         f'<stop offset="1" stop-color="{t["fg"]}"/>'
         f'<animateTransform attributeName="gradientTransform" type="translate" values="-300 0;1000 0;1000 0" '
         f'keyTimes="0;.28;1" dur="9s" begin="1.4s" repeatCount="indefinite"/></linearGradient></defs>']
    b.append(fadeup(text(0, 40, ROLE.upper(), 13, t["accent"], "m", 600, 3), 0.1))
    b.append(fadeup(text(0, 118, NAME, 66, "url(#sheen)", weight=700, ls=-2.2), 0.25, 20))
    b.append(fadeup(attention_tagline(t, 214), 0.5))
    x, meta = 0, []
    for i, m in enumerate(META):
        if i:
            meta.append(f'<circle cx="{x + 12}" cy="274" r="2" fill="{t["accent"]}" opacity=".7"/>')
            x += 26
        meta.append(text(x, 279, m.upper(), 12, t["faint"], "m", 500, 1.2))
        x += mono_w(m, 12, 1.2)
    b.append(fadeup("".join(meta), 0.75))
    b.append(draw_line(0, 318, 1000, t["line"], 0.9, 1.8))
    b.append(f'<rect x="0" y="317.5" width="90" height="2" fill="{t["accent"]}" opacity="0">'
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


MODEL_ID = "krishna-shrivastava/ai-ml-engineer"
MODEL_TAGS = ["computer-vision", "llm", "rag", "cyber-intelligence", "data-engineering", "pytorch"]
MODEL_ROWS = [
    ("BASE", "B.Tech CSE, AI & ML · Sanskriti University"),
    ("FINE-TUNED ON", "SIEM telemetry, company intel at scale, ViT research"),
    ("INTENDED USE", "LLM pipelines, computer vision, data & ML systems"),
    ("DEPLOYED AT", "xIoTz · Bengaluru"),
    ("OUT OF SCOPE", "Demos that never leave the notebook"),
    ("LIMITATIONS", "Turns every problem into a pipeline"),
    ("LICENSE", "open-collab · DMs open"),
]
MODEL_EVAL = [("Report time saved", "95%", .95), ("ViT val. accuracy (guava)", "98.9%", .989),
              ("F1, all disease classes", "0.98+", .98)]


def model_card(t):
    """About-me written as an ML model card: header, metadata, evaluation bars, usage snippet."""
    W, H, A = 1000, 520, t["accent"]
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>']
    # header: cube icon, model id, version
    cube = (f'<g transform="translate(34 40)" fill="none" stroke="{A}" stroke-width="1.6" stroke-linejoin="round">'
            f'<path d="M0 -12L11 -6V7L0 13L-11 7V-6Z"/><path d="M-11 -6L0 0L11 -6M0 0V13"/></g>')
    b.append(fadeup(cube + text(58, 46, MODEL_ID, 19, t["fg"], "m", 700, -.2)
                    + f'<rect x="{W - 118}" y="29" width="90" height="22" rx="11" fill="{t["accent_soft"]}" stroke="{A}" stroke-width=".8"/>'
                    + text(W - 73, 44, "v2026.12", 11, A, "m", 700, .6, "middle"), .1))
    # tags
    x, tags = 28, []
    for tg in MODEL_TAGS:
        w = mono_w(tg, 11, .3) + 22
        tags.append(f'<rect x="{x}" y="66" width="{w:.0f}" height="24" rx="6" fill="none" stroke="{t["line"]}"/>'
                    + f'<circle cx="{x + 10}" cy="78" r="2.5" fill="{A}" opacity=".8"/>'
                    + text(x + 17, 82, tg, 11, t["sub"], "m", 500, .3))
        x += w + 8
    b.append(fadeup("".join(tags), .25))
    b.append(draw_line(28, 108, W - 56, t["line"], .3, 1.4))
    # metadata table
    for i, (k, v) in enumerate(MODEL_ROWS):
        y = 142 + i * 34
        row = text(28, y, k, 10.5, t["faint"], "m", 700, 1.4) + text(176, y, v, 14.5, t["fg"] if i < 4 else t["sub"])
        if i < len(MODEL_ROWS) - 1:
            row += f'<rect x="28" y="{y + 13}" width="572" height="1" fill="{t["line"]}" opacity=".6"/>'
        b.append(fadeup(row, .4 + i * .07, 8))
    # evaluation panel
    px, pw = 636, 336
    ev = [f'<rect x="{px}" y="124" width="{pw}" height="236" rx="10" fill="{t["bg"]}" stroke="{t["line"]}"/>',
          text(px + 20, 150, "EVALUATION", 10.5, t["faint"], "m", 700, 1.4),
          text(px + pw - 20, 150, "held-out · real work", 10, t["faint"], "m", 500, .3, "end")]
    for i, (label, val, frac) in enumerate(MODEL_EVAL):
        y = 190 + i * 58
        ev.append(text(px + 20, y, label, 13, t["sub"]) + text(px + pw - 20, y, val, 18, A, weight=700, anchor="end"))
        ev.append(f'<rect x="{px + 20}" y="{y + 12}" width="{pw - 40}" height="4" rx="2" fill="{t["line"]}"/>')
        ev.append(f'<rect x="{px + 20}" y="{y + 12}" width="0" height="4" rx="2" fill="{A}">'
                  f'<animate attributeName="width" from="0" to="{(pw - 40) * frac:.1f}" begin="{.8 + i * .2:.1f}s" '
                  f'dur="1.6s" fill="freeze" {EASE}/></rect>')
    b.append(fadeup("".join(ev), .5, 10))
    # usage snippet with simple syntax colouring
    uy = 388
    kw, st, fn_, cm = A, t["sheen"] if t["bg"] == THEMES["dark"]["bg"] else "#B4400F", t["fg"], t["faint"]
    def code(y, parts):
        spans = "".join(f'<tspan fill="{c}">{escape(s_)}</tspan>' for s_, c in parts)
        return f'<text class="m" x="48" y="{y}" font-size="13" xml:space="preserve">{spans}</text>'
    snippet = [f'<rect x="28" y="{uy}" width="{W - 56}" height="108" rx="10" fill="{t["bg"]}" stroke="{t["line"]}"/>',
               text(48, uy + 24, "USAGE", 10.5, t["faint"], "m", 700, 1.4),
               text(W - 48, uy + 24, "python", 10, t["faint"], "m", 500, .3, "end"),
               code(uy + 52, [("from ", kw), ("talent ", fn_), ("import ", kw), ("Engineer", fn_)]),
               code(uy + 72, [("model ", fn_), ("= ", cm), ("Engineer", fn_), (".from_pretrained(", fn_),
                              (f'"{MODEL_ID}"', st), (")", fn_)]),
               code(uy + 92, [("model", fn_), (".ship(", fn_), ('"LLM pipeline"', st), (", eval=", fn_),
                              ("True", kw), (", deploy=", fn_), ("True", kw), (")", fn_),
                              ("   # → production, not a notebook", cm)])]
    last = len('model.ship("LLM pipeline", eval=True, deploy=True)   # → production, not a notebook')
    snippet.append(f'<rect x="{48 + 7.8 * (last + 1)}" y="{uy + 81}" width="7.5" height="15" fill="{t["fg"]}" opacity="0">'
                   f'<set attributeName="opacity" to="1" begin="1.6s"/>'
                   f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" begin="1.6s" '
                   f'repeatCount="indefinite"/></rect>')
    b.append(fadeup("".join(snippet), .9, 10))
    return svg(W, H, "".join(b), t)


# embedding map: (label, kind, x, y); kind P = project, W = work at xIoTz/Ganpat
EMBED_POINTS = [
    ("RoadSense", "P", 168, 150), ("Smart Surveillance", "P", 262, 128), ("TrainGuard", "P", 150, 232),
    ("Samudrika", "P", 288, 212), ("ViT leaf-disease research", "W", 196, 296), ("AeroVision", "P", 348, 262),
    ("Grace", "P", 500, 176),
    ("SOC AI platform", "W", 700, 128), ("AI security reports", "W", 838, 152), ("Fidera", "P", 716, 226),
    ("OrgIntel360", "W", 742, 320),
    ("CVD risk prediction", "P", 470, 334), ("IgG ML pipeline", "P", 588, 384), ("c2python", "P", 404, 392),
]
EMBED_CLUSTERS = [("VISION", 238, 212, 150, 112), ("LLM · SECURITY", 772, 182, 128, 88),
                  ("DATA · SYSTEMS", 560, 360, 220, 64)]
EMBED_QUERIES = [("real-time detection on video", 214, 186), ("LLM over security logs", 770, 176),
                 ("data pipelines at scale", 600, 352)]


def embedding(t):
    """Projects as points in a 2-D embedding: scattered start, converge into clusters, then kNN queries."""
    import random
    rnd = random.Random(11)
    W, H, A, N = 1000, 460, t["accent"], t["faint"]
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>',
         text(28, 34, "PROJECT EMBEDDINGS · 2-D PROJECTION", 10.5, N, "m", 700, 1.4)]
    legend = (f'<circle cx="{W - 232}" cy="30" r="4" fill="{A}"/>' + text(W - 222, 34, "project", 10.5, N, "m", 500)
              + f'<path d="M{W - 152} 25l5 5l-5 5l-5 -5z" fill="none" stroke="{A}" stroke-width="1.4"/>'
              + text(W - 140, 34, "work", 10.5, N, "m", 500)
              + f'<circle cx="{W - 88}" cy="30" r="1.6" fill="{N}"/>' + text(W - 80, 34, "skill", 10.5, N, "m", 500))
    b.append(fadeup(legend, .1))
    # cluster hulls, labels and a cloud of skill-token dots, revealed after points settle
    cl = []
    for name, cx, cy, rx, ry in EMBED_CLUSTERS:
        cl.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{t["accent_soft"]}" stroke="{A}" '
                  f'stroke-width=".8" stroke-dasharray="3 5" opacity=".7"/>')
        cl.append(text(cx, cy - ry - 8, name, 10.5, A, "m", 700, 1.6, "middle"))
        for _ in range(26):
            dx, dy = rnd.gauss(0, rx * .42), rnd.gauss(0, ry * .42)
            cl.append(f'<circle cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" r="1.5" fill="{N}" opacity=".55"/>')
    b.append(fadeup("".join(cl), 2.4, 0, 1.2))
    # points: start scattered, settle into place, then drift gently
    settle = 'calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"'
    for i, (label, kind, x, y) in enumerate(EMBED_POINTS):
        sx, sy = rnd.uniform(40, W - 40), rnd.uniform(60, H - 30)
        mark = (f'<circle r="5" fill="{A}"/>' if kind == "P" else
                f'<path d="M0 -6l6 6l-6 6l-6 -6z" fill="{t["card"]}" stroke="{A}" stroke-width="1.6"/>')
        right = x < 800
        lab = text(10 if right else -10, 4, label, 12.5, t["fg"], anchor="start" if right else "end")
        b.append(f'<g transform="translate({x} {y})"><g>'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;{rnd.uniform(-3, 3):.1f} {rnd.uniform(-3, 3):.1f};0 0" '
                 f'dur="{rnd.uniform(5, 8):.1f}s" begin="2.6s" repeatCount="indefinite"/><g>'
                 f'<animateTransform attributeName="transform" type="translate" from="{sx - x:.1f} {sy - y:.1f}" to="0 0" '
                 f'begin="{.3 + i * .04:.2f}s" dur="2.2s" fill="freeze" {settle}/>{mark}'
                 f'<g opacity="0"><set attributeName="opacity" to="1" begin="{2.5 + i * .05:.2f}s"/>{lab}</g></g></g></g>')
    # kNN queries hop between clusters once everything has settled
    C, SLOT, q = 9, 3, []
    for h, (qtext, qx, qy) in enumerate(EMBED_QUERIES):
        a, e = h * SLOT + .2, h * SLOT + 2.2
        near = sorted(EMBED_POINTS, key=lambda pnt: (pnt[2] - qx) ** 2 + (pnt[3] - qy) ** 2)[:3]
        g = [f'<line x1="{qx}" y1="{qy}" x2="{px}" y2="{py}" stroke="{t["fg"]}" stroke-width="1" stroke-dasharray="3 3" opacity=".55"/>'
             f'<circle cx="{px}" cy="{py}" r="10" fill="none" stroke="{A}" stroke-width="1.2"/>' for _, _, px, py in near]
        g.append(f'<circle cx="{qx}" cy="{qy}" r="4" fill="{t["fg"]}"/>'
                 f'<circle cx="{qx}" cy="{qy}" r="4" fill="none" stroke="{t["fg"]}">'
                 f'<animate attributeName="r" values="4;14" dur="1.2s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values=".8;0" dur="1.2s" repeatCount="indefinite"/></circle>')
        g.append(text(28, H - 22, "QUERY", 10.5, N, "m", 700, 1.4)
                 + text(84, H - 22, f"“{qtext}”", 12.5, t["fg"], "m", 500)
                 + text(W - 28, H - 22, "k = 3 · cosine", 10.5, N, "m", 500, .3, "end"))
        q.append(f'<g opacity="0">{cyc("opacity", 0, 1, a, e, C, .4)}{"".join(g)}</g>')
    b.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="3.2s"/>{"".join(q)}</g>')
    return svg(W, H, "".join(b), t)


def header(key, t):
    n, label = SECTIONS[key]
    W, H = 1000, 70
    b = [fadeup(text(0, 42, n, 13, t["accent"], "m", 600, 1) +
                text(36, 42, label, 22, t["fg"], weight=650, ls=-0.4), 0.1, 10),
         draw_line(0, 62, 1000, t["line"], 0.2, 1.6),
         draw_line(0, 61.5, 36, t["accent"], 0.2, 0.8, 2)]
    return svg(W, H, "".join(b), t)


# ------------------------------------------------------------ card scenes ----
# Each scene is a looping mini-demo drawn in a BW x BH band at the top of its project card.

BW, BH = 490, 120


def cyc(attr, v0, v1, a, b, C, ramp=.3):
    """Animate attr from v0 to v1 at second a, back to v0 at second b, looping every C seconds."""
    kt = ";".join(f"{x / C:.4f}" for x in (0, a, a + ramp, b, b + ramp, C))
    return (f'<animate attributeName="{attr}" values="{v0};{v0};{v1};{v1};{v0};{v0}" keyTimes="{kt}" '
            f'dur="{C}s" repeatCount="indefinite"/>')


def corners(x, y, w, h, color, L=8, sw=1.6):
    return (f'<path d="M{x} {y + L}V{y}H{x + L}M{x + w - L} {y}H{x + w}V{y + L}M{x + w} {y + h - L}V{y + h}H{x + w - L}'
            f'M{x + L} {y + h}H{x}V{y + h - L}" fill="none" stroke="{color}" stroke-width="{sw}"/>')


def chip(x, y, label, fg, bg, size=9):
    w = len(label) * size * .62 + 10
    return (f'<rect x="{x}" y="{y - size - 3}" width="{w:.0f}" height="{size + 6}" rx="2" fill="{bg}"/>'
            + text(x + 5, y, label, size, fg, "m", 700, .4))


def backdrop(t, dark):
    """Shared strip background for every card: one tone, a fine dot grid, a faint accent glow."""
    band = "#0B0F14" if dark else "#F4F6F8"
    return (f'<defs><pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse">'
            f'<circle cx="7" cy="7" r=".8" fill="{t["faint"]}" opacity="{.45 if dark else .35}"/></pattern>'
            f'<radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{t["accent"]}" '
            f'stop-opacity="{.10 if dark else .07}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/>'
            f'</radialGradient></defs><rect width="{BW}" height="{BH}" fill="{band}"/>'
            f'<rect width="{BW}" height="{BH}" fill="url(#dots)"/><rect width="{BW}" height="{BH}" fill="url(#glow)"/>')


def tag(x, y, label, t, anchor="start"):
    """Small caption used in the same corner style on every strip."""
    return text(x, y, label, 8, t["faint"], "m", 700, 1.3, anchor)


def sc_roadsense(t, dark):
    A, N = t["accent"], t["faint"]
    def strip(ox):
        g = [f'<rect x="{ox + x}" y="68" width="22" height="2" rx="1" fill="{N}" opacity=".6"/>' for x in range(0, BW, 44)]
        g += [f'<rect x="{ox}" y="{y}" width="{BW}" height="1" fill="{N}" opacity=".45"/>' for y in (32, 106)]
        for x, y, sev in ((90, 52, "LOW"), (265, 88, "HIGH"), (405, 54, "MED")):
            g.append(f'<ellipse cx="{ox + x}" cy="{y}" rx="16" ry="7" fill="{t["line"]}" stroke="{N}" stroke-width=".8"/>')
            g.append(f'<g>{corners(ox + x - 27, y - 14, 54, 28, A)}'
                     f'<animate attributeName="opacity" values="1;.5;1" dur="1.4s" repeatCount="indefinite"/></g>')
            g.append(chip(ox + x - 27, y - 17, f"pothole · {sev}", t["bg"], A, 8))
        return "".join(g)
    return (f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{BW} 0" dur="9s" '
            f'repeatCount="indefinite"/>{strip(0)}{strip(BW)}</g>' + tag(BW - 12, 14, "RT-DETR · INFERENCE", t, "end"))


def sc_samudrika(t, dark):
    A, N, F = t["accent"], t["faint"], t["fg"]
    def sea(line, fishc, w, op):
        wave = "M0 26" + "".join(f" Q{x + 20} {21 if (x // 40) % 2 else 31} {x + 40} 26" for x in range(0, BW, 40))
        g = [f'<path d="{wave}" fill="none" stroke="{line}" stroke-width="{w}" opacity="{op}"/>',
             f'<path d="M0 104Q60 92 120 102T250 100T380 104T490 98" fill="none" stroke="{line}" stroke-width="{w}" opacity="{op}"/>']
        g += [f'<path d="M{x} 102q-6 -14 0 -26q6 -12 0 -22" fill="none" stroke="{line}" stroke-width="{w}" opacity="{op}"/>'
              for x in (40, 214, 452)]
        for x0, y, dx, dur in ((120, 56, 60, 9), (300, 76, -70, 11), (380, 46, 40, 8)):
            g.append(f'<g><animateTransform attributeName="transform" type="translate" values="{x0} {y};{x0 + dx} {y + 5};{x0} {y}" '
                     f'dur="{dur}s" repeatCount="indefinite"/><ellipse rx="11" ry="5" fill="none" stroke="{fishc}" stroke-width="{w}"/>'
                     f'<path d="M-11 0L-19 -5V5Z" fill="none" stroke="{fishc}" stroke-width="{w}" stroke-linejoin="round"/>'
                     f'<circle cx="6" cy="-1" r="1.1" fill="{fishc}"/></g>')
        return "".join(g)
    x0, x1 = 80, 410
    slide = (f'values="{x0};{x1};{x0}" dur="8s" calcMode="spline" keyTimes="0;.5;1" '
             f'keySplines=".45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"')
    return (f'<defs><filter id="murky"><feGaussianBlur stdDeviation="1.8"/></filter>'
            f'<clipPath id="enh"><rect x="{x0}" y="0" width="{BW}" height="{BH}"><animate attributeName="x" {slide}/></rect></clipPath></defs>'
            f'<g filter="url(#murky)">{sea(N, N, 1.3, .8)}</g><g clip-path="url(#enh)">{sea(F, A, 1.3, .8)}</g>'
            f'<g><animateTransform attributeName="transform" type="translate" {slide.replace(f"{x0};{x1};{x0}", f"{x0} 0;{x1} 0;{x0} 0")}/>'
            f'<rect x="-.75" width="1.5" height="{BH}" fill="{A}"/><circle cy="{BH / 2}" r="8" fill="{A}"/>'
            f'<path d="M-3 {BH / 2 - 3}l-3 3l3 3M3 {BH / 2 - 3}l3 3l-3 3" fill="none" stroke="{t["bg"]}" stroke-width="1.3"/></g>'
            + tag(12, 14, "RAW", t) + tag(BW - 12, 14, "ENHANCED · FUnIE-GAN", t, "end"))


def sc_trainguard(t, dark):
    C, A, N = 6, t["accent"], t["faint"]
    fx, fy = 120, 62
    b = [f'<circle cx="{fx}" cy="{fy - 6}" r="23" fill="none" stroke="{N}" stroke-width="1.3"/>',
         f'<path d="M{fx - 40} {BH}q4 -30 40 -32q36 2 40 32" fill="none" stroke="{N}" stroke-width="1.3"/>']
    for k, (x, y) in enumerate(((fx - 8, fy - 10), (fx + 8, fy - 10), (fx, fy - 2), (fx - 7, fy + 6), (fx, fy + 8), (fx + 7, fy + 6))):
        b.append(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{A}" opacity="0">{cyc("opacity", 0, 1, .6 + k * .25, 5.2, C, .15)}</circle>')
    b.append(corners(fx - 38, fy - 40, 76, 72, A, 10, 1.8))
    b.append(f'<rect x="{fx - 36}" y="{fy - 38}" width="72" height="1.2" fill="{A}" opacity=".7">'
             f'<animate attributeName="y" values="{fy - 38};{fy + 30};{fy - 38}" dur="2.2s" repeatCount="indefinite"/></rect>')
    for k, seat in enumerate(("coach B2 · seat 34", "coach S4 · seat 12", "coach A1 · seat 07")):
        y = 40 + k * 24
        hl = (f'<rect x="232" y="{y - 13}" width="236" height="19" rx="3" fill="{t["accent_soft"]}" stroke="{A}" '
              f'stroke-width=".8" opacity="0">{cyc("opacity", 0, 1, 3.0, 5.4, C, .2)}</rect>' if k == 1 else "")
        b.append(hl + text(242, y, "TICKET", 8, N, "m", 700, 1.2) + text(300, y, seat, 10, t["sub"], "m", 500))
    b.append(f'<g opacity="0">{cyc("opacity", 0, 1, 3.6, 5.4, C, .2)}{chip(fx - 32, fy + 50, "✓ VERIFIED", t["bg"], A, 8)}</g>')
    return "".join(b) + tag(BW - 12, 14, "RESNET · FACE MATCH", t, "end")


def sc_surveillance(t, dark):
    A, S = t["accent"], t["sub"]
    tracks = [("M30 90C120 20 220 110 330 50S460 30 470 80", A, 9),
              ("M470 30C380 70 300 20 200 70S60 100 20 40", S, 11),
              ("M60 30C150 50 250 30 300 95S420 100 460 60", S, 13),
              ("M250 110C220 70 280 40 240 30", S, 7)]
    b = []
    for k, (d, c, dur) in enumerate(tracks):
        b.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1" stroke-dasharray="2 4" opacity=".4"/>')
        b.append(f'<g><animateMotion path="{d}" dur="{dur}s" repeatCount="indefinite"/>'
                 f'<rect x="-10" y="-10" width="20" height="20" fill="none" stroke="{c}" stroke-width="1.4"/>'
                 f'<circle r="2.2" fill="{c}"/>{chip(-10, -13, f"ID {k + 1}", t["bg"], c, 7)}</g>')
    return ("".join(b) + f'<circle cx="16" cy="11" r="3" fill="{A}"><animate attributeName="opacity" values="1;.2;1" '
            f'dur="1.2s" repeatCount="indefinite"/></circle>' + tag(24, 14, "CAM 02", t)
            + tag(BW - 12, 14, "YOLO11 + BYTETRACK", t, "end"))


def sc_fidera(t, dark):
    C, A, N = 8, t["accent"], t["faint"]
    b = [f'<path d="M34 24h38l14 14v66h-52z" fill="{t["card"]}" stroke="{N}" stroke-width="1.2"/>',
         f'<path d="M72 24v14h14" fill="none" stroke="{N}" stroke-width="1.2"/>']
    b += [f'<rect x="42" y="{50 + k * 10}" width="{36 - (k % 2) * 12}" height="2.5" rx="1.2" fill="{t["line"]}"/>' for k in range(5)]
    meta = [("author", "Finance Team"), ("gps", "12.97°N 77.59°E"), ("device", "iPhone 15 Pro"), ("created", "2025-09-14 10:42")]
    for k, (key, val) in enumerate(meta):
        y, a = 36 + k * 20, .7 + k * .9
        w = len(val) * 6.6 + 6
        b.append(f'<g>{cyc("opacity", 1, .35, a + .3, 6.8, C)}'
                 + text(120, y, key, 10, N, "m", 600) + text(190, y, val, 11, t["fg"], "m", 500) + '</g>')
        b.append(f'<rect x="186" y="{y - 4}" width="0" height="1.4" fill="{A}">{cyc("width", 0, w, a, 6.8, C, .35)}</rect>')
    b.append(f'<g opacity="0">{cyc("opacity", 0, 1, 4.6, 6.8, C, .3)}{chip(352, 112, "✓ METADATA STRIPPED", t["bg"], A, 8)}</g>')
    return "".join(b) + tag(BW - 12, 14, "EXIFTOOL · PRE-UPLOAD", t, "end")


def sc_c2python(t, dark):
    C, A = 7, t["accent"]
    c_src = ["int fib(int n) {", "  if (n < 2) return n;", "  return fib(n-1) + fib(n-2);", "}"]
    py = ["def fib(n):", "    if n < 2: return n", "    return fib(n-1) + fib(n-2)"]
    pre = 'xml:space="preserve"'
    b, defs = [], []
    for x, name in ((12, "fib.c"), (256, "fib.py")):
        b.append(f'<rect x="{x}" y="22" width="222" height="88" rx="6" fill="{t["card"]}" stroke="{t["line"]}"/>'
                 + tag(x + 10, 36, name.upper(), t))
    b.append(f'<g>{text(245, 70, "→", 16, A, anchor="middle")}'
             f'<animate attributeName="opacity" values="1;.3;1" dur="1.4s" repeatCount="indefinite"/></g>')
    for k, line in enumerate(c_src):
        y, a = 54 + k * 15, .5 + k * 1.3
        b.append(f'<rect x="16" y="{y - 11}" width="214" height="14" rx="2" fill="{t["accent_soft"]}" opacity="0">'
                 f'{cyc("opacity", 0, 1, a, a + 1.2, C, .15)}</rect>' + text(22, y, line, 10.5, t["sub"], "m", 500, extra=pre))
        if k < len(py):
            w = len(py[k]) * 6.4 + 4
            defs.append(f'<clipPath id="py{k}"><rect x="262" y="{y - 12}" height="16" width="0">'
                        f'{cyc("width", 0, w, a + .2, 6.4, C, .6)}</rect></clipPath>')
            b.append(f'<g clip-path="url(#py{k})">' + text(266, y, py[k], 10.5, t["fg"], "m", 500, extra=pre) + '</g>')
    return f'<defs>{"".join(defs)}</defs>' + "".join(b) + tag(BW - 12, 14, "LEX · PARSE · CODEGEN", t, "end")


SCENES = {"roadsense": sc_roadsense, "samudrika": sc_samudrika, "trainguard": sc_trainguard,
          "surveillance": sc_surveillance, "fidera": sc_fidera, "c2python": sc_c2python}


def odometer(num, right, y, size, color, begin, uid):
    """Digits roll up into place like an odometer; non-digits sit still. Right-aligned at x=right."""
    adv = {".": .3, "%": .88, "M": .86}
    slots = [(ch, adv.get(ch, .6) * size) for ch in num]
    x, out, LH = right - sum(w for _, w in slots), [], size * 1.25
    for k, (ch, w) in enumerate(slots):
        cx = x + w / 2
        if ch.isdigit():
            n = 10 + int(ch)
            digits = "".join(text(cx, y + j * LH, str(j % 10), size, color, weight=700, anchor="middle") for j in range(n + 1))
            out.append(f'<clipPath id="{uid}{k}"><rect x="{x - 2}" y="{y - size}" width="{w + 4}" height="{size * 1.2}"/></clipPath>'
                       f'<g clip-path="url(#{uid}{k})"><g><animateTransform attributeName="transform" type="translate" '
                       f'from="0 0" to="0 -{n * LH:.1f}" begin="{begin + k * .08:.2f}s" dur="{1.6 + k * .18:.2f}s" '
                       f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".12 .8 .2 1"/>{digits}</g></g>')
        else:
            out.append(text(cx, y, ch, size, color, weight=700, anchor="middle"))
        x += w
    return "".join(out)


def card(p, t, idx):
    W, H = 490, 230 + BH
    i = int(p["n"]) - 1
    # light tracing the border; each card offset so they never move in sync
    trace = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="url(#trace)" '
             f'stroke-width="1.5" stroke-linecap="round" pathLength="100" stroke-dasharray="14 86">'
             f'<animate attributeName="stroke-dashoffset" from="100" to="0" dur="9s" begin="-{i * 1.5}s" '
             f'repeatCount="indefinite"/></rect>')
    frame = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>',
             f'<clipPath id="bandclip"><rect x="1" y="1" width="{W-2}" height="24" rx="9.5"/>'
             f'<rect x="1" y="12" width="{W-2}" height="{BH - 12}"/></clipPath>',
             f'<g clip-path="url(#bandclip)">{backdrop(t, t["bg"] == THEMES["dark"]["bg"])}'
             f'{SCENES[p["slug"]](t, t["bg"] == THEMES["dark"]["bg"])}</g>',
             f'<rect x="0" y="{BH}" width="{W}" height="1" fill="{t["line"]}"/>']
    inner = [text(26, 40, p["n"], 12, t["accent"], "m", 600, 1),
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
    body = "".join(frame) + f'<g transform="translate(0 {BH})">{"".join(inner)}</g>' + trace
    return svg(W, H, defs + fadeup(body, 0.1 + idx * 0.08, 16), t)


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
            b.append(fadeup(odometer(num, 1000, my, 34, t["accent"], d + .3 + k * .15, f"o{i}{k}x") +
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
        files = {"aurora": aurora(t, name == "dark"), "hero": hero(t), "model": model_card(t), "embedding": embedding(t), "experience": experience(t), "stack": rows(STACK, t), "now": rows(NOW, t), "contact": contact(t)}
        for key in SECTIONS:
            files[f"h-{key}"] = header(key, t)
        for p in PROJECTS:
            files[f"p-{p['slug']}"] = card(p, t, PROJECTS.index(p))
        for f, content in files.items():
            (OUT / f"{f}-{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(list(OUT.glob('*-dark.svg'))) * 2} files to {OUT}")


if __name__ == "__main__":
    main()
