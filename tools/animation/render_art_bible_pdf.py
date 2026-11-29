#!/usr/bin/env python3
"""Render an A-Square production-bible Markdown file to a designed PDF."""
from __future__ import annotations
import argparse
import html
from pathlib import Path
import markdown
from weasyprint import HTML

CSS = r"""
@page {
  size: A4; margin: 19mm 18mm 21mm;
  @top-left { content: "A-SQUARE / VISUAL DEVELOPMENT"; color: #66717d; font: 700 8pt "DejaVu Sans"; letter-spacing: 1pt; }
  @top-right { content: "PRODUCTION BIBLE"; color: #8a929b; font: 8pt "DejaVu Sans"; }
  @bottom-left { content: "A-SQUARE PRODUCTION BIBLE / INTERNAL ART DIRECTION"; color: #8a929b; font: 7pt "DejaVu Sans"; }
  @bottom-right { content: counter(page); color: #344253; font: 700 9pt "DejaVu Sans"; }
}
@page:first { margin: 0; @top-left { content: ""; } @top-right { content: ""; } @bottom-left { content: ""; } @bottom-right { content: ""; } }
* { box-sizing: border-box; }
html { color: #1e2834; background: #fff; }
body { margin: 0; font-family: "DejaVu Sans", sans-serif; font-size: 9.2pt; line-height: 1.52; color: #26313d; }
.cover { height: 297mm; padding: 35mm 23mm 25mm; color: #f4f5f4; background: #101e2a; page-break-after: always; position: relative; }
.cover .eyebrow { color: #9ec9c2; font-size: 8.5pt; letter-spacing: 2.3pt; font-weight: 700; text-transform: uppercase; margin: 0 0 22mm; }
.cover h1 { color: #f7f3e9; font-size: 31pt; line-height: 1.1; max-width: 155mm; margin: 0 0 8mm; letter-spacing: -0.8pt; }
.cover .subtitle { color: #a8c7c6; font-size: 13pt; line-height: 1.42; max-width: 145mm; margin-bottom: 23mm; }
.cover .rule { width: 60mm; height: 1.1mm; background: #c99b5c; margin: 0 0 12mm; }
.cover .meta { color: #c5d0d4; font-size: 8.5pt; line-height: 1.9; }
.cover .footer { position: absolute; left: 23mm; bottom: 22mm; color: #91a2ad; font-size: 7.5pt; letter-spacing: 1pt; }
.contents { page-break-after: always; }
.contents h1 { color: #183445; font-size: 24pt; border-bottom: 2px solid #c99b5c; padding-bottom: 5mm; margin: 0 0 8mm; }
.contents ul { list-style: none; margin: 0; padding-left: 5mm; }
.contents > ul { padding-left: 0; columns: 2; column-gap: 10mm; column-fill: auto; }
.contents > ul > li { break-inside: avoid; padding-right: 2mm; }
.contents li { margin: 0 0 2.3mm; }
.contents a { color: #2a5262; text-decoration: none; }
.contents ul ul { border-left: 1px solid #d8e0e2; margin: 2mm 0 3mm 2mm; padding-left: 5mm; font-size: 8.3pt; }
.markdown h1 { color: #16384a; font-size: 20pt; line-height: 1.16; margin: 0 0 7mm; padding-bottom: 3mm; border-bottom: 1.4px solid #c99b5c; page-break-after: avoid; }
.markdown h2 { color: #1b5662; font-size: 13pt; margin: 8mm 0 3mm; page-break-after: avoid; }
.markdown h3 { color: #8b6336; font-size: 10pt; margin: 6mm 0 2mm; page-break-after: avoid; }
.markdown p { margin: 0 0 3.2mm; orphans: 3; widows: 3; }
.markdown strong { color: #1b3342; }
.markdown ul, .markdown ol { margin: 1mm 0 4mm; padding-left: 7mm; }
.markdown li { margin: 0 0 1.7mm; }
.markdown blockquote { margin: 4mm 0; padding: 3mm 5mm; border-left: 3px solid #c99b5c; background: #f4f6f4; color: #4d5b65; }
.markdown code { font-family: "DejaVu Sans Mono", monospace; font-size: 8pt; background: #edf1f1; padding: .3mm .8mm; }
.markdown pre { white-space: pre-wrap; background: #162633; color: #e7eeee; padding: 4mm; border-radius: 2mm; font: 7.3pt/1.45 "DejaVu Sans Mono", monospace; page-break-inside: avoid; }
.markdown pre code { background: transparent; color: inherit; padding: 0; }
.markdown hr { border: 0; border-top: 1px solid #dce2e3; margin: 6mm 0; }
.markdown a { color: #276b76; overflow-wrap: anywhere; }
.markdown table { width: 100%; border-collapse: collapse; margin: 4mm 0 6mm; font-size: 7.8pt; }
.markdown th { text-align: left; background: #1a4353; color: white; padding: 2.1mm; }
.markdown td { border: 1px solid #dce2e3; padding: 1.9mm; vertical-align: top; }
.markdown tr { page-break-inside: avoid; }
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--subtitle", required=True)
    parser.add_argument("--volume", required=True)
    parser.add_argument("--scope", required=True)
    args = parser.parse_args()
    raw = args.input.read_text(encoding="utf-8")
    parts = raw.split("\n---\n", 1)
    source = parts[1] if len(parts) == 2 else raw
    md = markdown.Markdown(
        extensions=["extra", "toc", "sane_lists", "tables"],
        extension_configs={"toc": {"toc_depth": "1-2"}},
    )
    body = md.convert(source)
    toc = md.toc or "<p>Contents are generated from section headings.</p>"
    cover = f"""
    <section class="cover">
      <div class="eyebrow">PROJECT A-SQUARE / ART & CINEMATIC PRODUCTION</div>
      <h1>{html.escape(args.title)}</h1>
      <div class="subtitle">{html.escape(args.subtitle)}</div>
      <div class="rule"></div>
      <div class="meta">
        {html.escape(args.volume)}<br>
        Revision: 29 November 2026<br>
        Offline authoring: Blender 5.2.5 LTS<br>
        Runtime reference: Godot 4.4.x / Android<br>
        Scope: {html.escape(args.scope)}<br>
        Status: production standard; visual approval is a separate gate
      </div>
      <div class="footer">ORIGINAL BANGLADESH-ROOTED GAME EXPERIENCE</div>
    </section>
    """
    document = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(args.title)}</title><style>{CSS}</style></head><body>{cover}<nav class="contents"><h1>Contents</h1>{toc}</nav><main class="markdown">{body}</main></body></html>"""
    args.output.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=document, base_url=str(args.input.parent.resolve())).write_pdf(args.output)
    if not args.output.is_file() or args.output.stat().st_size < 15000:
        raise SystemExit("PDF_EXPORT_GATE: output is missing or unexpectedly small")
    print(f"PDF_EXPORT_PASS: {args.output} ({args.output.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
