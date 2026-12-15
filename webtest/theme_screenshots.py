"""Captures light/dark theme screenshots of the built web UI (web/dist).

Run after `npm run build` in web/:

    python3 webtest/theme_screenshots.py

Serves web/dist on loopback only and writes PNGs to webtest/screenshots/:
{light,dark}-{desktop,mobile}.png for the editor view and
{light,dark}-{desktop,mobile}-device.png for the device view.
"""

import asyncio
import functools
import http.server
import os
import threading

from playwright.async_api import async_playwright

WEBTEST_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(WEBTEST_DIR, ".."))
DIST = os.path.join(REPO_ROOT, "web", "dist")
OUT = os.path.join(WEBTEST_DIR, "screenshots")

SIZES = (("desktop", 1280), ("mobile", 390))


async def main():
    os.makedirs(OUT, exist_ok=True)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIST)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_address[1]}/index.html"
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for scheme in ("light", "dark"):
            for size_label, width in SIZES:
                ctx = await browser.new_context(viewport={"width": width, "height": 900}, color_scheme=scheme)
                page = await ctx.new_page()
                await page.goto(url, wait_until="networkidle")
                await page.wait_for_timeout(600)
                await page.screenshot(path=os.path.join(OUT, f"{scheme}-{size_label}.png"), full_page=True)
                await page.click("#tabConnect")
                await page.wait_for_timeout(400)
                await page.screenshot(path=os.path.join(OUT, f"{scheme}-{size_label}-device.png"), full_page=True)
                await ctx.close()
        await browser.close()
    server.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
