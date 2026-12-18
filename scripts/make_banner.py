"""Generate the Vantaz Analytics profile banners (dark and light) as animated SVG.

Layout follows the metro-map banner of github.com/rodrigobustamante: a title block on the
left with a typing rotator, and on the right three lines that carry data from the
operation (sensors, telemetry, ERP) through a data platform and ML models to the
outputs (alerts, reports, decisions).
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

# Vantaz logo mark (faceted gem, vector from vantaz.com), viewBox 0 0 68 83,
# coloured with the Analytics palette.
MARK = [
    ("M5.82 30.35L26.07 65.15L55.65 0L30.74 7.2L5.82 30.35Z", "top"),
    ("M67.79 50.82L50.55 73.93L26.07 82.51V65.15L42.34 30.35L67.79 50.82Z", "bottom"),
    ("M55.65 0L64.93 19.97L67.79 50.82L42.34 30.35L55.65 0Z", "right"),
    ("M5.82 30.35L0 44.57L2.91 66.6L16.57 81.14L26.07 82.51V65.15L5.82 30.35Z", "left"),
    ("M26.07 65.93C25.79 65.93 25.53 65.78 25.39 65.54L5.45 31.27L5.82 30.36L6.41 29.81"
     "L25.98 63.45L54.66 0.29L55.65 0L56.08 0.94L26.78 65.48C26.66 65.75 26.4 65.92 26.11"
     " 65.94C26.1 65.94 26.08 65.94 26.07 65.94V65.93Z", "facet"),
]

# Palette from the Vantaz Analytics logo (github.com/Vantaz-Analytics avatar):
# navy #092334, blue #206e8c, teal #2f8a99, #31a1ad, aqua #4ec1c6, mist #89cece.
THEMES = {
    "dark": dict(bg="#092334", border="#17394b", title="#f0f8f8", sub="#9fbac4",
                 muted="#6f8f9c", accent="#4ec1c6", train="#f0f8f8", facet="#ffffff",
                 line_a="#4ec1c6", line_b="#89cece", line_c="#2f8a99",
                 top="#2f8a99", bottom="#31a1ad", right="#4ec1c6", left="#206e8c"),
    "light": dict(bg="#f4fafa", border="#d3e6e8", title="#092334", sub="#3d5866",
                  muted="#5f7a87", accent="#206e8c", train="#092334", facet="#ffffff",
                  line_a="#31a1ad", line_b="#89cece", line_c="#206e8c",
                  top="#2f8a99", bottom="#31a1ad", right="#4ec1c6", left="#206e8c"),
}

ROTATOR = [
    "flotation optimization",
    "belt failure prediction",
    "energy optimization",
    "fleet monitoring",
    "automated reporting",
]
CHAR_W = 9.75  # ui-monospace at 16px
CYCLE = 15  # seconds for the whole rotation


def rotator(c):
    n = len(ROTATOR)
    slot = 1 / n
    clips, texts, cursor_x, cursor_t = [], [], [], []
    for i, word in enumerate(ROTATOR):
        w = round(len(word) * CHAR_W)
        s = i * slot
        kt = [0, s, s + 0.06, s + 0.16, s + 0.19, 1]
        kt = [round(k, 2) for k in kt]
        clips.append(
            f'    <clipPath id="clip-{i}"><rect x="88" y="198" height="22" width="0">'
            f'<animate attributeName="width" dur="{CYCLE}s" repeatCount="indefinite" '
            f'keyTimes="{";".join(map(str, kt))}" values="0;0;{w};{w};0;0"/></rect></clipPath>'
        )
        texts.append(f'    <text x="88" y="214" clip-path="url(#clip-{i})">{word}</text>')
        cursor_t += kt[1:5] if i else [0] + kt[1:5]
        cursor_x += [88, 88 + w, 88 + w, 88] if i else [88, 88, 88 + w, 88 + w, 88]
    cursor_t.append(1)
    cursor_x.append(88)
    return "\n".join(clips), "\n".join(texts), cursor_t, cursor_x


def banner(theme):
    c = THEMES[theme]
    clips, texts, ct, cx = rotator(c)
    mark = "\n".join(f'    <path d="{d}" fill="{c[k]}"/>' for d, k in MARK)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="1200" height="280" role="img" aria-labelledby="title desc">
  <title id="title">Vantaz Analytics</title>
  <desc id="desc">Data, machine learning and AI for mining. A metro-style map carries data from sensors, telemetry and ERP through a data platform and ML models to alerts, reports and decisions.</desc>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .static {{ display: none; }}
    @media (prefers-reduced-motion: reduce) {{ .trains, .rotator {{ display: none; }} .static {{ display: inline; }} }}
  </style>
  <rect x="1" y="1" width="1198" height="278" rx="16" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="2"/>
  <g transform="translate(64 64) scale(0.74)">
{mark}
  </g>
  <text x="128" y="112" class="sans" font-size="46" font-weight="700" fill="{c["title"]}" letter-spacing="-1">Vantaz Analytics</text>
  <text x="64" y="162" class="sans" font-size="21" fill="{c["sub"]}">Data, machine learning and AI for mining</text>
  <defs>
{clips}
  </defs>
  <g class="mono" font-size="16" fill="{c["accent"]}">
    <text x="64" y="214" fill="{c["muted"]}">&gt;</text>
    <g class="rotator">
{texts}
      <rect y="200" width="9" height="18" fill="{c["accent"]}" x="88">
        <animate attributeName="x" dur="{CYCLE}s" repeatCount="indefinite" keyTimes="{";".join(str(round(t, 2)) for t in ct)}" values="{";".join(map(str, cx))}"/>
        <animate attributeName="opacity" dur="1s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.5;0.5;1" calcMode="discrete"/>
      </rect>
    </g>
    <text class="static" x="88" y="214">process optimization · predictive maintenance</text>
  </g>
  <g fill="none" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <path id="l-a" d="M600,210 H800 L880,130 H1160" stroke="{c["line_a"]}"/>
    <path id="l-b" d="M840,30 V170 L920,250 H1160" stroke="{c["line_b"]}"/>
    <path id="l-c" d="M620,90 H960 L1000,130 L1080,210 H1160" stroke="{c["line_c"]}"/>
  </g>
  <g class="trains">
    <circle r="5" fill="{c["train"]}"><animateMotion dur="7s" begin="0s" repeatCount="indefinite"><mpath href="#l-a"/></animateMotion></circle>
    <circle r="5" fill="{c["train"]}"><animateMotion dur="7s" begin="-3.5s" repeatCount="indefinite"><mpath href="#l-a"/></animateMotion></circle>
    <circle r="5" fill="{c["train"]}"><animateMotion dur="6s" begin="-1s" repeatCount="indefinite"><mpath href="#l-b"/></animateMotion></circle>
    <circle r="5" fill="{c["train"]}"><animateMotion dur="8s" begin="-2s" repeatCount="indefinite"><mpath href="#l-c"/></animateMotion></circle>
    <circle r="5" fill="{c["train"]}"><animateMotion dur="8s" begin="-6s" repeatCount="indefinite"><mpath href="#l-c"/></animateMotion></circle>
  </g>
  <circle cx="700" cy="210" r="6" fill="{c["bg"]}" stroke="{c["line_a"]}" stroke-width="3"/>
  <circle cx="720" cy="90" r="6" fill="{c["bg"]}" stroke="{c["line_c"]}" stroke-width="3"/>
  <circle cx="840" cy="50" r="6" fill="{c["bg"]}" stroke="{c["line_b"]}" stroke-width="3"/>
  <circle cx="1060" cy="250" r="6" fill="{c["bg"]}" stroke="{c["line_b"]}" stroke-width="3"/>
  <circle cx="1120" cy="130" r="6" fill="{c["bg"]}" stroke="{c["line_a"]}" stroke-width="3"/>
  <circle cx="1120" cy="210" r="6" fill="{c["bg"]}" stroke="{c["line_c"]}" stroke-width="3"/>
  <circle cx="840" cy="170" r="9" fill="{c["bg"]}" stroke="{c["title"]}" stroke-width="3"/>
  <circle cx="1000" cy="130" r="9" fill="{c["bg"]}" stroke="{c["title"]}" stroke-width="3"/>
  <g class="mono" font-size="12" fill="{c["muted"]}">
    <text x="700" y="238" text-anchor="middle">sensors</text>
    <text x="720" y="72" text-anchor="middle">telemetry</text>
    <text x="856" y="55" text-anchor="start">ERP</text>
    <text x="1060" y="234" text-anchor="middle">reports</text>
    <text x="1120" y="112" text-anchor="middle">alerts</text>
    <text x="1120" y="194" text-anchor="middle">decisions</text>
    <text x="824" y="175" text-anchor="end">data platform</text>
    <text x="1014" y="116" text-anchor="start">ML models</text>
  </g>
</svg>
'''


OUT.mkdir(parents=True, exist_ok=True)
for t in THEMES:
    (OUT / f"banner-{t}.svg").write_text(banner(t), encoding="utf-8")
    print("wrote", OUT / f"banner-{t}.svg")
