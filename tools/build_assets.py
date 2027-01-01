#!/usr/bin/env python3
"""Generate the masthead SVG used by the profile README.

Edit the values below, then run (on Windows use `py -3`):

    python tools/build_assets.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

BLACK = "#0A0A0A"
WHITE = "#F2F2F2"
GRAY = "#A3A3A3"
NEON = "#39FF14"

SANS = "'Helvetica Neue', Helvetica, Arial, 'Segoe UI', 'Yu Gothic', 'Hiragino Sans', sans-serif"

NAME = "TAKOYAKI"
ROLE = "STUDENT DEVELOPER / 個人開発者"
TAGLINE = "WEB TOOLS · GAMES · AI"


def build_masthead() -> None:
    w, h = 1200, 290
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(NAME)} — Student Developer / 個人開発者">
  <rect width="{w}" height="{h}" fill="{BLACK}"/>
  <rect x="64" y="56" width="64" height="6" fill="{NEON}"/>
  <text x="60" y="184" font-family="{SANS}" font-size="154" font-weight="800" letter-spacing="-2" fill="{WHITE}">{escape(NAME)}</text>
  <rect x="64" y="222" width="1072" height="1" fill="#2B2B2B"/>
  <text x="64" y="258" font-family="{SANS}" font-size="24" font-weight="700" letter-spacing="3" fill="{NEON}">{escape(ROLE)}</text>
  <text x="1136" y="258" text-anchor="end" font-family="{SANS}" font-size="20" font-weight="500" letter-spacing="3" fill="{GRAY}">{escape(TAGLINE)}</text>
</svg>'''
    (OUT / "masthead.svg").write_text(svg + "\n", encoding="utf-8")
    print("wrote assets/masthead.svg")


if __name__ == "__main__":
    build_masthead()
