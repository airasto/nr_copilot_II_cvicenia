# -*- coding: utf-8 -*-
# python3 build_lib.py course_dir out.docx  -> knižnica promptov z cvičení
import sys, os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
CDIR, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]
sys.path.insert(0, CDIR)
from ex_data import BLOCKS
import kurz_nastavenia as conf
SLATE, SKY, INK = RGBColor(0x5C, 0x69, 0x70), RGBColor(0x1E, 0x86, 0xAE), RGBColor(0x2D, 0x36, 0x3B)
D = Document()
st = D.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11); st.font.color.rgb = INK
for s in D.sections: s.left_margin = s.right_margin = Cm(2.2)
p = D.add_paragraph(); r = p.add_run("IVIT - Inštitút vzdelávania informačných technológií"); r.font.size = Pt(9); r.font.color.rgb = SLATE
p = D.add_paragraph(); r = p.add_run("Knižnica promptov"); r.bold = True; r.font.size = Pt(22)
p = D.add_paragraph(); r = p.add_run(conf.COURSE); r.font.color.rgb = SKY; r.font.size = Pt(13)
D.add_paragraph("Prompty z cvičení kurzu. Údaje v [hranatých zátvorkách] nahraďte vlastnými. Výstup od Copilota pred použitím vždy skontrolujte.")
for b, title, lst in BLOCKS:
    if not any(x.get("prompt") for x in lst): continue
    p = D.add_paragraph(); r = p.add_run(f"Modul {b.zfill(2)} · {title}"); r.bold = True; r.font.size = Pt(14); r.font.color.rgb = SKY
    p.paragraph_format.space_before = Pt(14)
    for x in lst:
        if not x.get("prompt"): continue
        p = D.add_paragraph(); r = p.add_run(f"{x['id']} {x['nazov']}"); r.bold = True; r.font.size = Pt(12)
        p = D.add_paragraph(); r = p.add_run(x["ciel"]); r.italic = True; r.font.color.rgb = SLATE
        t = D.add_table(rows=1, cols=1); t.style = "Table Grid"
        c = t.cell(0, 0); c.text = ""
        lines = x["prompt"].split("\n")
        c.paragraphs[0].add_run(lines[0])
        for ln in lines[1:]: c.add_paragraph(ln)
        D.add_paragraph()
D.save(OUT); print("lib ok")
