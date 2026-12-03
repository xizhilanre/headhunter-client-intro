# -*- coding: utf-8 -*-
"""Render a client-profile HTML to A4 PDF, export previews, and check layout.

Usage:
    python render_pdf.py --html client-profile.html
    python render_pdf.py --html client-profile.html --pdf out.pdf
    python render_pdf.py --html client-profile.html --preview-dir preview

Requirements:
    pip install playwright pymupdf
    # Edge is used as the browser channel; no Chromium download needed.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def measure_layout(page) -> list[dict]:
    """Return per-page body/footer geometry in CSS px."""
    return page.evaluate(
        """() => {
          return [...document.querySelectorAll('.page')].map((page, i) => {
            const pr = page.getBoundingClientRect();
            const content = page.querySelector('.loc-banner, .jobs, .body, .p2body');
            const foot = page.querySelector('.foot');
            const b = content ? content.getBoundingClientRect() : null;
            const f = foot ? foot.getBoundingClientRect() : null;
            return {
              page: i + 1,
              bodyBottom: b ? +(b.bottom - pr.top).toFixed(1) : null,
              footTop: f ? +(f.top - pr.top).toFixed(1) : null,
              pageHeight: +pr.height.toFixed(1)
            };
          });
        }"""
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    default_html = Path(__file__).resolve().parent / "client-profile-template.html"
    parser.add_argument("--html", default=str(default_html), help="input HTML")
    parser.add_argument("--pdf", default=None, help="output PDF (default: same name as HTML)")
    parser.add_argument("--preview-dir", default=None, help="PNG preview directory")
    parser.add_argument("--dpi", type=int, default=130, help="preview DPI")
    parser.add_argument("--channel", default="msedge", help="Playwright browser channel")
    parser.add_argument("--no-preview", action="store_true", help="skip PNG previews")
    args = parser.parse_args()

    html = Path(args.html).resolve()
    if not html.exists():
        print(f"ERROR: HTML not found: {html}", file=sys.stderr)
        return 1

    pdf = Path(args.pdf).resolve() if args.pdf else html.with_suffix(".pdf")
    preview_dir = Path(args.preview_dir).resolve() if args.preview_dir else pdf.parent / "preview"

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel=args.channel)
        except Exception:
            # Fallback for machines without Edge; requires `playwright install chromium`.
            browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": 794, "height": 1123},
            device_scale_factor=2,
        )
        page.goto(html.as_uri())
        page.emulate_media(media="print")
        page.wait_for_timeout(800)

        layout = measure_layout(page)
        for item in layout:
            body_bottom = item["bodyBottom"]
            foot_top = item["footTop"]
            if body_bottom is not None and foot_top is not None:
                gap = round(foot_top - body_bottom, 1)
                flag = "OK" if gap >= 30 else "WARN"
                print(f"page {item['page']}: content bottom {body_bottom}px, "
                      f"footer top {foot_top}px, gap {gap}px [{flag}]")
            else:
                print(f"page {item['page']}: body/footer not found")

        pdf.parent.mkdir(parents=True, exist_ok=True)
        page.pdf(
            path=str(pdf),
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        )
        browser.close()

    print(f"PDF: {pdf} ({os.path.getsize(pdf) / 1024 / 1024:.2f} MB)")

    try:
        import pymupdf
    except ImportError:
        print("pymupdf not installed; skip page count / previews.")
        return 0

    doc = pymupdf.open(str(pdf))
    print(f"pages: {len(doc)}  size: {doc[0].rect.width:.1f} x {doc[0].rect.height:.1f} pt")
    if len(doc) != 2:
        print("WARN: expected 2 pages.")

    if not args.no_preview:
        preview_dir.mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(doc):
            out = preview_dir / f"p{i + 1}.png"
            page.get_pixmap(dpi=args.dpi).save(str(out))
            print(f"preview: {out}")

    # out-of-bounds text check
    for i, page in enumerate(doc):
        w, h = page.rect.width, page.rect.height
        bad = []
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    x0, y0, x1, y1 = span["bbox"]
                    if x0 < -1 or y0 < -1 or x1 > w + 1 or y1 > h + 1:
                        bad.append(span["text"][:30])
        if bad:
            print(f"WARN: page {i + 1} has {len(bad)} out-of-bounds text spans: {bad[:5]}")

    doc.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
