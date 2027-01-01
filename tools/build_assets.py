#!/usr/bin/env python3
"""Generate the neon / cyber SVG assets used by the profile README.

Edit the constants or data below, then run (on Windows use `py -3`):

    python tools/build_assets.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

# --- palette -----------------------------------------------------------------
NEON = "#39FF14"
NEON_PALE = "#E6FFE0"
BG = "#050805"
BLACK = "#000000"

MONO = "Consolas, 'Cascadia Mono', 'SFMono-Regular', Menlo, 'DejaVu Sans Mono', monospace"
JP = "'Yu Gothic', 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', 'Meiryo', sans-serif"

# --- content -----------------------------------------------------------------
NAME = "TAKOYAKI"
ROLE = "STUDENT DEVELOPER  //  個人開発者"
TAGLINE = "WEB TOOLS  ·  GAMES  ·  AI"
PROMPT = "root@takoyaki:~$ ./profile.sh"

SECTIONS = [
    ("01", "ABOUT", "自己紹介"),
    ("02", "SKILLS", "スキル"),
    ("03", "PROJECTS", "制作物"),
    ("04", "GITHUB STATS", "統計"),
]

SKILLS = [
    "HTML5", "CSS", "JavaScript", "PHP", "JSON",
    "C#", "Unity", "Git", "GitHub",
]

LINKS = [
    ("website", "WEBSITE"),
    ("x", "X"),
    ("qiita", "QIITA"),
    ("github", "GITHUB"),
]


def write(name: str, svg: str) -> None:
    (OUT / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print(f"wrote assets/{name}")


def mono_width(text: str, size: float, spacing: float = 0.0, factor: float = 0.6) -> float:
    return len(text) * size * factor + max(0, len(text) - 1) * spacing


def chip_svg(x: float, y: float, label: str, size: float = 19, spacing: float = 1.2,
             pad_x: float = 18, height: float = 36) -> tuple[float, str]:
    """A black chip with a neon border and neon monospace text."""
    w = round(mono_width(label, size, spacing, 0.62) + pad_x * 2, 1)
    baseline = y + height / 2 + size * 0.36
    svg = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="6" '
        f'fill="{BLACK}" stroke="{NEON}" stroke-opacity="0.8" stroke-width="1.5"/>'
        f'<text x="{x + w / 2:.1f}" y="{baseline:.1f}" text-anchor="middle" '
        f'font-family="{MONO}" font-size="{size}" font-weight="700" '
        f'letter-spacing="{spacing}" fill="{NEON}">{escape(label)}</text>'
    )
    return w, svg


# --- banner ------------------------------------------------------------------
def build_banner() -> None:
    w, h = 1280, 320
    cx = 640 + 9  # compensate trailing letter-spacing
    svg = f'''
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{NAME} — Student Developer / 個人開発者">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#000000"/>
      <stop offset="0.55" stop-color="#020a04"/>
      <stop offset="1" stop-color="#05170b"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.42" r="0.58">
      <stop offset="0" stop-color="{NEON}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{NEON}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{NEON}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{NEON}" stop-opacity="0.95"/>
      <stop offset="1" stop-color="{NEON}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{NEON}" stroke-opacity="0.09" stroke-width="1"/>
    </pattern>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="{NEON}" fill-opacity="0.035"/>
    </pattern>
    <filter id="glow" x="-20%" y="-40%" width="140%" height="180%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="soft" x="-30%" y="-60%" width="160%" height="220%">
      <feGaussianBlur stdDeviation="2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="clip"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16"/></clipPath>
  </defs>

  <g clip-path="url(#clip)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <rect width="{w}" height="{h}" fill="url(#grid)"/>
    <rect width="{w}" height="{h}" fill="url(#halo)"/>
    <rect width="{w}" height="{h}" fill="url(#scan)"/>
  </g>

  <!-- terminal header line -->
  <g font-family="{MONO}" font-size="16" letter-spacing="1">
    <text x="66" y="46" fill="{NEON}" fill-opacity="0.85">{escape(PROMPT)}</text>
    <circle cx="1112" cy="40.5" r="5" fill="{NEON}" filter="url(#soft)"/>
    <text x="1126" y="46" fill="{NEON}" letter-spacing="3">ONLINE</text>
  </g>

  <!-- hero title with glitch offsets -->
  <g font-family="{MONO}" font-weight="800" font-size="112" letter-spacing="18" text-anchor="middle">
    <text x="{cx + 5}" y="170" fill="#0B4A0B" fill-opacity="0.9">{NAME}</text>
    <text x="{cx - 5}" y="170" fill="#D8FFD0" fill-opacity="0.22">{NAME}</text>
    <text x="{cx}" y="170" fill="{NEON}" filter="url(#glow)">{NAME}</text>
  </g>

  <rect x="{640 - 170}" y="190" width="340" height="2" fill="url(#fade)"/>

  <text x="640" y="232" text-anchor="middle" font-family="{MONO}" font-size="26"
        font-weight="700" letter-spacing="6" fill="{NEON_PALE}">{escape(ROLE)}</text>
  <text x="640" y="268" text-anchor="middle" font-family="{MONO}" font-size="15"
        letter-spacing="7" fill="{NEON}" fill-opacity="0.85">{escape(TAGLINE)}</text>

  <!-- footer micro text -->
  <g font-family="{MONO}" font-size="12" letter-spacing="2" fill="{NEON}" fill-opacity="0.55">
    <text x="66" y="302">SYS://TAKOYAKI-1208</text>
    <text x="1214" y="302" text-anchor="end">JA / EN  //  UTF-8</text>
  </g>

  <!-- corner brackets -->
  <g fill="none" stroke="{NEON}" stroke-width="3" stroke-linecap="square">
    <path d="M24 56 V24 H56"/>
    <path d="M{w - 24} 56 V24 H{w - 56}"/>
    <path d="M24 {h - 56} V{h - 24} H56"/>
    <path d="M{w - 24} {h - 56} V{h - 24} H{w - 56}"/>
  </g>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="none" stroke="{NEON}" stroke-opacity="0.5" stroke-width="2"/>
</svg>'''
    write("banner.svg", svg)


# --- section headers ---------------------------------------------------------
def build_section(num: str, en: str, jp: str) -> None:
    w, h = 1200, 52
    en_text = f"{num} // {en}"
    en_x = 36
    en_size = 22
    en_w = mono_width(en_text, en_size, 2, 0.6)
    jp_x = round(en_x + en_w + 34, 1)
    jp_size = 21
    jp_w = sum(jp_size if ord(c) > 0x2E7F else jp_size * 0.6 for c in jp) + max(0, len(jp) - 1)
    line_x1 = round(jp_x + jp_w + 28, 1)
    line_x2 = 1144
    line = ""
    if line_x1 < line_x2:
        line = (f'<line x1="{line_x1}" y1="26.5" x2="{line_x2}" y2="26.5" stroke="{NEON}" '
                f'stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 7" stroke-linecap="round"/>')
    svg = f'''
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{num} // {en} — {jp}">
  <defs>
    <filter id="g" x="-20%" y="-60%" width="140%" height="220%">
      <feGaussianBlur stdDeviation="2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="c"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="8"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="{BG}"/>
    <rect x="1" y="1" width="15" height="{h - 2}" fill="{NEON}"/>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="8" fill="none" stroke="{NEON}" stroke-opacity="0.7" stroke-width="1.5"/>
  <text x="{en_x}" y="34" font-family="{MONO}" font-size="{en_size}" font-weight="700"
        letter-spacing="2" fill="{NEON}" filter="url(#g)">{escape(en_text)}</text>
  <text x="{jp_x}" y="34" font-family="{JP}" font-size="{jp_size}" font-weight="700"
        letter-spacing="1" fill="{NEON_PALE}">{escape(jp)}</text>
  {line}
  <rect x="1158" y="19.5" width="14" height="14" fill="{NEON}"/>
</svg>'''
    write(f"section-{en.lower().replace(' ', '-')}.svg", svg)


# --- skills panel ------------------------------------------------------------
def build_skills() -> None:
    w, h = 1200, 106
    x, y = 30, 54
    chips = []
    for label in SKILLS:
        cw, chip = chip_svg(x, y, label)
        chips.append(chip)
        x = round(x + cw + 12, 1)
    svg = f'''
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Skills: {escape(', '.join(SKILLS))}">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="8" fill="{BG}" stroke="{NEON}" stroke-opacity="0.7" stroke-width="1.5"/>
  <g font-family="{MONO}" font-size="15">
    <text x="30" y="32" font-weight="700" fill="{NEON}" fill-opacity="0.9">&gt;_ skills --list</text>
    <text x="1170" y="32" text-anchor="end" fill="{NEON}" fill-opacity="0.5" letter-spacing="1">{len(SKILLS)} ITEMS</text>
  </g>
  <line x1="24" y1="42" x2="1176" y2="42" stroke="{NEON}" stroke-opacity="0.25" stroke-width="1" stroke-dasharray="4 6"/>
  {''.join(chips)}
</svg>'''
    write("skills.svg", svg)


# --- link buttons ------------------------------------------------------------
def build_links() -> None:
    for slug, label in LINKS:
        text = f"[ {label} ]"
        size, spacing, height = 16, 1.5, 34
        w = round(mono_width(text, size, spacing, 0.62) + 30, 1)
        baseline = height / 2 + size * 0.36
        svg = f'''
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" viewBox="0 0 {w} {height}" role="img" aria-label="{escape(label)}">
  <rect x="1" y="1" width="{w - 2}" height="{height - 2}" rx="6" fill="{BLACK}" stroke="{NEON}" stroke-opacity="0.85" stroke-width="1.5"/>
  <text x="{w / 2:.1f}" y="{baseline:.1f}" text-anchor="middle" font-family="{MONO}" font-size="{size}"
        font-weight="700" letter-spacing="{spacing}" fill="{NEON}">{escape(text)}</text>
</svg>'''
        write(f"btn-{slug}.svg", svg)


def main() -> None:
    build_banner()
    for num, en, jp in SECTIONS:
        build_section(num, en, jp)
    build_skills()
    build_links()


if __name__ == "__main__":
    main()
