#!/usr/bin/env python3
"""Render the profile masthead (assets/masthead.png) from tools/masthead.html.

The masthead is a minimal MS-DOS text-mode screen (IBM VGA font, neon
green on black). Edit tools/masthead.html, then run from the repository root:

    python tools/build_assets.py

Requirements: Python 3 and Playwright (`pip install playwright`), plus a
Chromium-based browser (Chrome or Edge). Set CHROME_PATH to use a specific
browser executable.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "tools" / "masthead.html"
OUT = ROOT / "assets" / "masthead.png"

WIDTH, HEIGHT, SCALE = 1200, 260, 2

BROWSERS = (
    os.environ.get("CHROME_PATH"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
)


def main() -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("error: Playwright is not installed. Run: pip install playwright", file=sys.stderr)
        return 1

    if not SOURCE.is_file():
        print(f"error: {SOURCE} not found", file=sys.stderr)
        return 1

    executable = next((path for path in BROWSERS if path and Path(path).is_file()), None)

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(executable_path=executable) if executable else p.chromium.launch()
        except Exception as exc:  # noqa: BLE001
            print(f"error: could not launch a Chromium browser: {exc}", file=sys.stderr)
            return 1

        context = browser.new_context(
            viewport={"width": WIDTH, "height": HEIGHT},
            device_scale_factor=SCALE,
        )
        page = context.new_page()
        page.goto(SOURCE.as_uri(), wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        page.wait_for_timeout(300)

        OUT.parent.mkdir(exist_ok=True)
        page.screenshot(
            path=str(OUT),
            clip={"x": 0, "y": 0, "width": WIDTH, "height": HEIGHT},
        )
        browser.close()

    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
