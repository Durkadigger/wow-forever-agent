#!/usr/bin/env python3
"""Build a character report from a template, so item stats are copied and never retyped.

  python scripts/report_build.py --profile data/bis/<spec>.json --template <template.md> --out <report.md> [--pool <member log.md>] [--share] [--pdf]

The template is ordinary markdown with these extras:

  {{stats:Item Name}}    the item's full stat line from the gear file (source tags removed, Use / Chance in bold)
  {{where:Item Name}}    the item's Where / Source cell from the gear file
  {{type:Item Name}}     cloth, leather or mail, read from that Where cell
  {{place:Item Name}}    the Where cell without the armor type (use beside {{type:}})
  {{debates}}            the debates table from the profile, as `bis_check.py --debates-table` prints it
  <!--personal--> ... <!--/personal-->    kept in the personal version, removed with --share
  <!--share--> ... <!--/share-->          kept only with --share
  With --share every ticked box [x] becomes an empty box [ ].

Layout hints for the PDF, each on a line of its own:
  <!--footer: text-->        printed with the page number at the foot of every page
  <!--cols: 3,8,20-->        relative column widths of the next table
  <!--size: 8.5-->           font size of the next table
  <!--pagebreak-->
  A line starting with "## " begins a new page.

An item name that is not in the pool stops the build: add the item to the gear file first.
Run scripts/bis_check.py --report on the finished .md afterwards. The PDF is a rendering of that .md.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bis_check as bc  # noqa: E402


def fill(template: str, pool: dict, prof: dict, share: bool) -> str:
    keep, drop = ("share", "personal") if share else ("personal", "share")
    t = re.sub(rf"(?ms)^<!--{drop}-->\n.*?^<!--/{drop}-->\n", "", template)       # whole-line blocks
    t = re.sub(rf"<!--{drop}-->.*?<!--/{drop}-->", "", t)                          # inline spans
    t = re.sub(rf"(?m)^<!--/?{keep}-->\n", "", t)
    t = re.sub(rf"<!--/?{keep}-->", "", t)
    left = re.findall(r"<!--/?(?:personal|share)-->", t)
    if left:
        sys.exit(f"Unbalanced personal/share markers in the template: {left[:3]}")
    missing = []

    def item(name):
        it = pool.get(bc.norm_name(name))
        if it is None or it["incomplete"]:
            missing.append(name)
        return it

    def stats(m):
        it = item(m.group(1))
        if it is None:
            return "?"
        s = re.sub(r"\s{2,}", " ", bc.TAG.sub("", it["raw"]).replace("**", "")).strip()
        return re.sub(r"\b(Use|Chance):", r"**\1:**", s)

    def where(m):
        it = item(m.group(1))
        if it is None:
            return "?"
        s = re.sub(r"\s{2,}", " ", bc.TAG.sub("", it["where"])).strip()
        return re.sub(r"\s+([.,;])", r"\1", s)   # a removed tag leaves " ." behind

    t = re.sub(r"\{\{stats:([^}]+)\}\}", stats, t)
    ARMOR = r"(Cloth|Leather|Mail|Plate)"

    def armor_type(m):
        """cloth, leather or mail, read from the item's Where cell in the gear file."""
        it = item(m.group(1))
        found = [] if it is None else re.findall(r"\b" + ARMOR + r"\b", bc.TAG.sub("", it["where"]))
        return found[-1].lower() if found else "type not confirmed"

    def place(m):
        """The Where cell without its armor type, for tables that show {{type:}} beside the name."""
        return re.sub(r"[.,;]?\s*\b" + ARMOR + r"\b\.?$", "", where(m)).strip()

    t = re.sub(r"\{\{where:([^}]+)\}\}", where, t)
    t = re.sub(r"\{\{type:([^}]+)\}\}", armor_type, t)
    t = re.sub(r"\{\{place:([^}]+)\}\}", place, t)
    t = t.replace("{{debates}}", bc.debates_table(prof))
    if missing:
        sys.exit("Not in the item pool with full stats: " + "; ".join(sorted(set(missing))) + ". Add them to the gear file first.")
    stray = re.findall(r"\{\{[^}]*\}\}", t)
    if stray:
        sys.exit(f"Unknown placeholder(s): {stray[:3]}")
    return t.replace("[x]", "[ ]") if share else t


def render_pdf(md: str, out: pathlib.Path) -> int:
    """Landscape letter, readable when printed. Returns the page count."""
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import landscape, letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    base, bold, sym = "Helvetica", "Helvetica-Bold", None
    fonts = pathlib.Path("C:/Windows/Fonts")
    try:
        for name, f in (("Body", "arial.ttf"), ("Body-Bold", "arialbd.ttf"), ("Body-Italic", "ariali.ttf"), ("Body-BoldItalic", "arialbi.ttf")):
            pdfmetrics.registerFont(TTFont(name, str(fonts / f)))
        pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold", italic="Body-Italic", boldItalic="Body-BoldItalic")
        base, bold = "Body", "Body-Bold"
        pdfmetrics.registerFont(TTFont("Sym", str(fonts / "seguisym.ttf")))
        sym = "Sym"
    except Exception:
        pass                                    # not on Windows: built-in fonts, boxes drawn as text

    def inline(s: str) -> str:
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", s)
        if sym:
            s = s.replace("[ ]", f'<font name="{sym}">\u2610</font>').replace("[x]", f'<font name="{sym}">\u2611</font>')
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
        return re.sub(r"`([^`]+)`", r'<font face="Courier">\1</font>', s)

    body = ParagraphStyle("body", fontName=base, fontSize=10, leading=13, spaceAfter=5)
    h1 = ParagraphStyle("h1", fontName=bold, fontSize=17, leading=21, spaceAfter=4)
    h2 = ParagraphStyle("h2", fontName=bold, fontSize=14, leading=18, spaceAfter=5)
    h3 = ParagraphStyle("h3", fontName=bold, fontSize=11.5, leading=15, spaceBefore=7, spaceAfter=3)
    bullet = ParagraphStyle("bullet", parent=body, leftIndent=14, bulletIndent=3, spaceAfter=2.5)
    note = ParagraphStyle("note", parent=body, leftIndent=8, textColor=colors.HexColor("#333333"))

    page = landscape(letter)
    margin = 34
    width = page[0] - 2 * margin
    footer = "Report"
    story, para = [], []
    cols = size = None
    fresh_page, title_page = True, False

    def flush():
        if para:
            story.append(Paragraph(inline(" ".join(para)), body))
            para.clear()

    lines = md.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("<!--"):
            flush()
            m = re.match(r"<!--\s*(footer|cols|size|pagebreak)\s*:?\s*(.*?)\s*-->", s)
            if m and m.group(1) == "footer":
                footer = m.group(2)
            elif m and m.group(1) == "cols":
                cols = [float(x) for x in m.group(2).split(",")]
            elif m and m.group(1) == "size":
                size = float(m.group(2))
            elif m and m.group(1) == "pagebreak":
                story.append(PageBreak()); fresh_page = True
        elif s.startswith("# "):
            flush(); story.append(Paragraph(inline(s[2:]), h1)); title_page = True
        elif s.startswith("## "):
            flush()
            if not fresh_page and not title_page:      # the first section shares the page with the title
                story.append(PageBreak())
            story.append(Paragraph(inline(s[3:]), h2)); fresh_page = title_page = False
        elif s.startswith("### "):
            flush(); story.append(Paragraph(inline(s[4:]), h3)); fresh_page = False
        elif s.startswith("|"):
            flush()
            tbl = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip()); i += 1
            i -= 1
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in tbl if not set(r) <= set("|-: ")]
            n = len(rows[0])
            fs = size or 9
            cell = ParagraphStyle("cell", fontName=base, fontSize=fs, leading=fs * 1.2)
            head = ParagraphStyle("head", parent=cell, fontName=bold)
            data = [[Paragraph(inline(c), head) for c in rows[0]]]
            data += [[Paragraph(inline(c), cell) for c in (r + [""] * n)[:n]] for r in rows[1:]]
            if cols and len(cols) == n:
                w = cols
            else:
                w = [max(5, min(46, max(len(re.sub(r"[*`]", "", r[j])) if j < len(r) else 0 for r in rows))) for j in range(n)]
            t = Table(data, colWidths=[width * x / sum(w) for x in w], repeatRows=1)
            t.setStyle(TableStyle([
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9A9A9A")),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E2E2E2")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F6F6F6")]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]))
            story += [t, Spacer(1, 6)]
            cols = size = None
            fresh_page = False
        elif re.match(r"[-*] ", s):
            flush(); story.append(Paragraph(inline(s[2:]), bullet, bulletText="\u2022")); fresh_page = False
        elif re.match(r"\d+\. ", s):
            flush()
            num, text = s.split(". ", 1)
            story.append(Paragraph(inline(text), bullet, bulletText=f"{num}.")); fresh_page = False
        elif s.startswith("> "):
            flush(); story.append(Paragraph(inline(s[2:]), note)); fresh_page = False
        elif not s:
            flush()
        else:
            para.append(s); fresh_page = False
        i += 1
    flush()

    def foot(canvas, doc):
        canvas.saveState()
        canvas.setFont(base, 8)
        canvas.setFillColor(colors.HexColor("#444444"))
        canvas.drawString(margin, 20, footer)
        canvas.drawRightString(page[0] - margin, 20, f"Page {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(str(out), pagesize=page, leftMargin=margin, rightMargin=margin, topMargin=30, bottomMargin=36,
                            title=footer, author="")
    doc.build(story, onFirstPage=foot, onLaterPages=foot)
    return doc.page


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profile", required=True)
    ap.add_argument("--template", required=True)
    ap.add_argument("--out", required=True, help="the finished report, .md")
    ap.add_argument("--pool", action="append", help="extra item files, such as the member's log (personal version only)")
    ap.add_argument("--share", action="store_true", help="build the share copy: no personal blocks, all boxes empty")
    ap.add_argument("--pdf", action="store_true", help="also write a landscape-letter PDF next to the .md")
    args = ap.parse_args()

    import json
    prof = json.loads(pathlib.Path(args.profile).read_text(encoding="utf-8"))
    files = [bc.ROOT / prof["gear_file"]] + [pathlib.Path(p) for p in (args.pool or [])]
    pool = bc.build_pool(files, bc.Out())
    md = fill(pathlib.Path(args.template).read_text(encoding="utf-8"), pool, prof, args.share)
    out = pathlib.Path(args.out)
    out.write_text(md, encoding="utf-8")
    print(f"wrote {out}")
    if args.pdf:
        pdf = out.with_suffix(".pdf")
        print(f"wrote {pdf} ({render_pdf(md, pdf)} pages)")


if __name__ == "__main__":
    main()
