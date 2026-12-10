# -*- coding: utf-8 -*-
# Rozloženie snímok v px (plátno 1920 × 1080) -> deck.json
# Výstup spracujú render_html.py (HTML prezentácia) a render_pptx.js (PowerPoint).
import json, re, sys, os
CDIR = os.path.abspath(sys.argv[1]); OUTJ = sys.argv[2]
sys.path.insert(0, CDIR)
from slides_data import S
from ex_data import BLOCKS
from kurz_nastavenia import COURSE, FN
try:
    from kurz_nastavenia import SHORT
except ImportError:
    SHORT = {}
EX = {x["id"]: x for _, _, lst in BLOCKS for x in lst}

INK, SLATE, SKY, SKYD = "2D363B", "5C6970", "51BBE2", "1E86AE"
SOFT, TINT, LINE, MUTED, WHITE = "F2F5F7", "E6F5FB", "DCE3E7", "7D898F", "FFFFFF"
L, R = 120, 1800          # okraje obsahu
TOP, BOT = 290, 940       # obsahová plocha

def nb(s):
    """Jednopísmenové predložky a spojky nezostanú na konci riadka."""
    return re.sub(r'(?<![\w])([aAiIkKoOsSuUvVzZ]) ', '\\1\u00a0', s or "")

def est_lines(text, px, width):
    cw = px * 0.55
    n, cur = 1, 0.0
    for w in (text or "").replace("\u00a0", "_").split(" "):
        ww = len(w) * cw
        if cur == 0: cur = ww
        elif cur + cw + ww <= width: cur += cw + ww
        else: n += 1; cur = ww
    return n

def T(x, y, w, h, paras, valign="top", name=None):
    ps = []
    for p in paras:
        if isinstance(p, str): p = {"runs": [{"t": p}]}
        for r in p["runs"]: r["t"] = nb(r["t"])
        ps.append(p)
    return {"type": "text", "x": x, "y": y, "w": w, "h": h, "paras": ps, "valign": valign, "name": name}

def P(t, size=38, color=INK, bold=False, italic=False, align="left", after=0):
    return {"runs": [{"t": t, "size": size, "color": color, "bold": bold, "italic": italic}], "align": align, "after": after}

def RECT(x, y, w, h, fill, radius=0, line=None, lw=0, name=None):
    return {"type": "rect", "x": x, "y": y, "w": w, "h": h, "fill": fill, "radius": radius, "line": line, "lw": lw, "name": name}

def ELL(x, y, w, h, fill=None, line=None, lw=0):
    return {"type": "ellipse", "x": x, "y": y, "w": w, "h": h, "fill": fill, "line": line, "lw": lw}

def IMG(x, y, w, h, src):
    return {"type": "img", "x": x, "y": y, "w": w, "h": h, "src": src}

def badge(cx, cy, d, txt, fill=SKY, color=WHITE, size=None):
    return [ELL(cx - d / 2, cy - d / 2, d, d, fill=fill),
            T(cx - d / 2, cy - d / 2, d, d, [P(txt, size or int(d * 0.42), color, True, align="center")], "middle")]

# ------------------------------------------------------------------ typy snímok
def s_title(s):
    E = [RECT(1240, 0, 680, 1080, SLATE),
         ELL(1330, 230, 620, 620, line=SKY, lw=36),
         IMG(1440, 340, 400, 400, "logo_icon_white.png"),
         IMG(L, 96, 456, 216, "logo_h_color.png"),
         T(L, 430, 1040, 270, [P(s["title"], 84, INK, True)], "bottom"),
         T(L, 720, 1040, 70, [P(s["sub"], 38, SKYD)]),
         RECT(0, 846, 1240, 12, SLATE), RECT(0, 834, 150, 36, SKY),
         T(L, 890, 1040, 60, [P(s["lector"], 38, SLATE, True)])]
    return "TITLE", E

def s_section(s):
    E = [ELL(1380, 560, 760, 760, line="6E7C83", lw=40),
         T(L, 300, 420, 380, [P(s["num"], 250, SKY, True)], "middle"),
         T(560, 300, 1240, 210, [P(s["title"], 88, WHITE, True)], "bottom"),
         T(560, 530, 1180, 110, [P(s["sub"], 40, "DCE3E7")]),
         RECT(560, 672, 330, 66, SKY, 33),
         T(560, 672, 330, 66, [P(s["time"], 32, WHITE, True, align="center")], "middle")]
    return "SECTION", E

def s_break(s):
    E = [ELL(1300, 200, 680, 680, line="7FCDEA", lw=40),
         T(L, 340, 1100, 220, [P(s["title"], 160, WHITE, True)], "bottom"),
         T(L, 580, 1100, 90, [P(s["sub"], 56, WHITE)])]
    return "BREAK", E

def s_end(s):
    E = [IMG(L, 96, 456, 216, "logo_h_white.png"),
         ELL(1300, 380, 800, 800, line="6E7C83", lw=40),
         T(L, 470, 1200, 200, [P(s["title"], 140, WHITE, True)], "bottom"),
         T(L, 700, 1200, 70, [P(s["lector"], 44, WHITE, True)]),
         T(L, 780, 1200, 60, [P(s["contact"], 36, SKY)])]
    return "END", E

def s_cards(s):
    items, cols = s["items"], s.get("cols", 2)
    rows = (len(items) + cols - 1) // cols
    gap = 40
    cw = (R - L - gap * (cols - 1)) / cols
    ch = min(300, (BOT - TOP - gap * (rows - 1)) / rows)
    y0 = TOP + ((BOT - TOP) - (rows * ch + (rows - 1) * gap)) / 2
    hs, bs = (48, 42) if cols == 2 else (42, 38)
    E = []
    for i, (h, b) in enumerate(items):
        c, r = i % cols, i // cols
        x, y = L + c * (cw + gap), y0 + r * (ch + gap)
        E.append(RECT(x, y, cw, ch, SOFT, 24))
        if s.get("numbered"):
            E += badge(x + 92, y + ch / 2, 92, h)
            E.append(T(x + 170, y + 30, cw - 210, ch - 60, [P(b, 44, INK, True)], "middle"))
        else:
            E.append(ELL(x + 44, y + 52, 22, 22, fill=SKY))
            E.append(T(x + 84, y + 34, cw - 124, 64, [P(h, hs, INK, True)], "middle"))
            E.append(T(x + 44, y + 116, cw - 88, ch - 140, [P(b, bs, SLATE)]))
    return "CONTENT", E

def s_compare(s):
    E, gap = [], 48
    w = (R - L - gap) / 2
    for k, (side, fill, hc, dot) in enumerate([(s["left"], SOFT, INK, SKY), (s["right"], SLATE, WHITE, SKY)]):
        x = L + k * (w + gap)
        tc = SLATE if k == 0 else WHITE
        E.append(RECT(x, TOP, w, BOT - TOP, fill, 24))
        E.append(T(x + 56, TOP + 44, w - 112, 70, [P(side[0], 52, hc, True)], "middle"))
        fs = 42 if sum(len(t) for t in side[1]) < 150 else 40
        paras = []
        for it in side[1]:
            q = P(it, fs, tc, after=30); q["bullet"] = True; paras.append(q)
        E.append(T(x + 56, TOP + 150, w - 100, BOT - TOP - 190, paras))
    return "CONTENT", E

def s_steps(s):
    items, n = s["items"], len(s["items"])
    cw = (R - L) / n
    cy = TOP + 120
    E = [RECT(L + cw / 2, cy - 4, cw * (n - 1), 8, LINE)]
    hs = 50 if n <= 4 else 46
    for i, (h, b) in enumerate(items):
        x = L + i * cw
        E += badge(x + cw / 2, cy, 110, str(i + 1))
        E.append(T(x + 16, cy + 100, cw - 32, 130, [P(h, hs, INK, True, align="center")], "top"))
        E.append(T(x + 16, cy + 240, cw - 32, 220, [P(b, 42, SLATE, align="center")], "top"))
    if s.get("foot"):
        E.append(RECT(L, 830, R - L, 100, TINT, 50))
        E.append(T(L + 60, 830, R - L - 120, 100, [P(s["foot"], 38, INK, True, align="center")], "middle"))
    return "CONTENT", E

def s_table(s, x=L, w=R - L, fs=36):
    head, rows, hi = s["head"], s["rows"], s.get("highlight", -1)
    n = len(head)
    first = w * 0.28 if n > 2 else w * 0.4
    colw = [first] + [(w - first) / (n - 1)] * (n - 1)
    rh = 130 if len(rows) <= 3 else 110
    return {"type": "table", "x": x, "y": TOP, "w": w, "colw": colw, "rh": rh, "fs": fs,
            "head": [nb(h) for h in head], "rows": [[nb(c) for c in r] for r in rows], "hi": hi}

def s_tablesl(s):
    return "CONTENT", [s_table(s, fs=40)]

def s_matrix(s):
    tw = 1150
    E = [s_table(s, L, tw, 34)]
    x, w = L + tw + 50, R - (L + tw + 50)
    y = TOP
    for t in s["side"]:
        h = max(120, est_lines(t, 36, w - 80) * 46 + 60)
        E.append(RECT(x, y, w, h, TINT, 20))
        E.append(T(x + 40, y, w - 80, h, [P(t, 36, INK, True)], "middle"))
        y += h + 24
    return "CONTENT", E

def s_statement(s):
    E = [ELL(1420, 300, 640, 640, line=TINT, lw=44),
         RECT(L, 360, 16, 300, SKY, 8),
         T(L + 70, 330, 1200, 260, [P(s["big"], 76 if len(s["big"]) < 60 else 66, INK, True)], "middle"),
         T(L + 70, 610, 1200, 260, [P(s.get("sub", ""), 40, SLATE)])]
    return "CONTENT", E

def s_prompt(s):
    pw = 1060 if s.get("side") else R - L
    E = [RECT(L, TOP, pw, BOT - TOP, SOFT, 24),
         T(L + 50, TOP + 36, pw - 100, 44, [P(s.get("label", "PRÍKLAD PROMPTU"), 28, SKYD, True)])]
    paras = [P(t, s.get("fs", 36), INK, after=14) for t in s["prompt"].split("\n")]
    E.append(T(L + 50, TOP + 96, pw - 100, BOT - TOP - 130, paras))
    if s.get("side"):
        x, w = L + pw + 50, R - (L + pw + 50)
        n = len(s["side"]); gap = 22
        h = (BOT - TOP - gap * (n - 1)) / n
        for i, (hh, bb) in enumerate(s["side"]):
            y = TOP + i * (h + gap)
            E.append(RECT(x, y, w, h, TINT if i % 2 == 0 else WHITE, 20, line=None if i % 2 == 0 else LINE, lw=0 if i % 2 == 0 else 3))
            E.append(T(x + 36, y + 14, w - 72, 50, [P(hh, 36, SKYD, True)], "middle"))
            E.append(T(x + 36, y + 66, w - 72, h - 76, [P(bb, 36, INK)]))
    return "CONTENT", E

def s_agenda(s):
    rows = s["rows"]
    half = (len(rows) + 1) // 2
    E, gap = [], 60
    cw = (R - L - gap) / 2
    rh = (BOT - TOP) / half
    for i, (t, lbl) in enumerate(rows):
        c, r = i // half, i % half
        x, y = L + c * (cw + gap), TOP + r * rh
        special = lbl in ("Obed", "Koniec", "Prestávka")
        if special:
            E.append(RECT(x, y + 8, cw, rh - 16, TINT, 18))
        else:
            E.append(RECT(x, y + rh - 2, cw, 2, LINE))
        E.append(T(x + 24, y, 170, rh, [P(t, 40, SKYD, True)], "middle"))
        E.append(T(x + 210, y, cw - 230, rh, [P(lbl, 38, INK, special)], "middle"))
    return "CONTENT", E

def s_tools(s):
    items = s["items"]
    gap = 36
    cw = (R - L - gap * 3) / 4
    E = []
    for i, (name, good, lim) in enumerate(items):
        x = L + i * (cw + gap)
        E.append(RECT(x, TOP, cw, BOT - TOP, SOFT, 24))
        E.append(T(x + 36, TOP + 30, cw - 72, 104, [P(name, 44, INK, True)], "middle"))
        E.append(RECT(x + 36, TOP + 146, cw - 72, 3, LINE))
        E.append(T(x + 36, TOP + 168, cw - 72, 40, [P("VHODNÝ NA", 28, SKYD, True)]))
        E.append(T(x + 36, TOP + 214, cw - 72, 220, [P(good, 34, INK)]))
        E.append(T(x + 36, TOP + 448, cw - 72, 40, [P("LIMIT", 28, SLATE, True)]))
        E.append(T(x + 36, TOP + 494, cw - 72, 150, [P(lim, 34, SLATE)]))
    return "CONTENT", E

def s_checklist(s):
    items = s["items"]
    rh = (BOT - TOP) / len(items)
    E = []
    for i, t in enumerate(items):
        y = TOP + i * rh
        E.append(RECT(L, y + 10, R - L, rh - 20, SOFT if i % 2 == 0 else WHITE, 20))
        E += badge(L + 70, y + rh / 2, 70, "✓", size=36)
        E.append(T(L + 140, y, R - L - 180, rh, [P(t, s.get("fs", 44), INK, i == s.get("bold", -1))], "middle"))
    return "CONTENT", E

def s_timeline(s):
    items = s["items"]
    n = len(items)
    cw = (R - L) / n
    cy = TOP + 200
    E = [RECT(L, cy - 5, R - L, 10, LINE)]
    for i, (d, t) in enumerate(items):
        x = L + i * cw
        last, old = i == n - 1, i in s.get("dim", [])
        col = SKY if last else (LINE if old else SLATE)
        E.append(ELL(x + 40 - 26, cy - 26, 52, 52, fill=col))
        E.append(T(x + 14, TOP + 30, cw - 40, 110, [P(d, 52, SKYD if last else (MUTED if old else INK), True)], "bottom"))
        E.append(T(x + 14, cy + 60, cw - 60, 200, [P(t, 38, MUTED if old else INK, last)]))
    if s.get("foot"):
        E.append(RECT(L, 800, R - L, 120, SLATE, 24))
        E.append(T(L + 60, 800, R - L - 120, 120, [P(s["foot"], 38, WHITE, True)], "middle"))
    return "CONTENT", E

def s_exercise(s):
    x = EX[s["ex"]]
    steps = s.get("steps") or x["postup"]
    lead = None
    if x.get("situacie"):
        lead, steps = x["postup"][0], x["situacie"]
    E = []
    # ľavý panel
    pw = 600
    E.append(RECT(L, TOP, pw, BOT - TOP, SLATE, 24))
    E.append(T(L + 48, TOP + 40, pw - 96, 44, [P("CIEĽ", 28, SKY, True)]))
    E.append(T(L + 48, TOP + 90, pw - 96, 260, [P(x["ciel"], 38, WHITE, True)]))
    y = TOP + 90 + est_lines(x["ciel"], 38, pw - 96) * 47 + 50
    if x["podklady"]:
        E.append(T(L + 48, y, pw - 96, 44, [P("PODKLADY", 28, SKY, True)]))
        y += 52
        E.append(T(L + 48, y, pw - 96, BOT - y - 30,
                   [P(FN.get(f, f), 34, "E3E8EB", after=10) for f in x["podklady"]]))
    # pravá strana – kroky
    sx = L + pw + 70
    sw = R - sx
    y = TOP + 10
    if lead:
        E.append(T(sx, y, sw, 60, [P(lead, 36, SLATE)]))
        y += est_lines(lead, 36, sw) * 45 + 24
    avail_bottom = BOT - (120 if x.get("prompt") else 0)
    fs = 42 if len(steps) <= 3 else 38
    avail = avail_bottom - y - 20
    while fs > 36 and sum(max(70, est_lines(t, fs, sw - 110) * fs * 1.25) + (34 if len(steps) <= 3 else 22) for t in steps) > avail:
        fs -= 2
    for i, t in enumerate(steps):
        n = est_lines(t, fs, sw - 110)
        h = max(70, n * int(fs * 1.25))
        E += badge(sx + 32, y + 32, 64, str(i + 1) if not lead else chr(65 + i) if False else str(i + 1), size=30)
        E.append(T(sx + 100, y + 2, sw - 110, h, [P(t, fs, INK)]))
        y += h + (34 if len(steps) <= 3 else 22)
    if x.get("prompt"):
        E.append(RECT(sx, BOT - 96, sw, 96, TINT, 48))
        E.append(T(sx + 50, BOT - 96, sw - 100, 96, [P("Prompt skopírujte zo stránky s cvičeniami", 34, SKYD, True)], "middle"))
    return "CONTENT", E


def s_exercise2(s):
    E = []
    gap = 60
    cw = (R - L - gap) / 2
    for k, eid in enumerate(s["ex"]):
        x = EX[eid]
        cx = L + k * (cw + gap)
        steps = SHORT.get(eid) or x["postup"]
        E.append(RECT(cx, TOP, cw, 124, SLATE, 24))
        E += badge(cx + 64, TOP + 62, 80, eid, size=30)
        E.append(T(cx + 124, TOP + 12, cw - 148, 62, [P(x["nazov"], 38 if len(x["nazov"]) < 30 else 32, WHITE, True)], "middle"))
        E.append(T(cx + 124, TOP + 74, cw - 148, 38, [P(f"{x['cas']}  ·  MODUL {eid.split('.')[0].zfill(2)}", 26, SKY, True)], "middle"))
        y = TOP + 150
        E.append(T(cx, y, cw, 100, [P(x["ciel"], 34, INK, True)]))
        y += est_lines(x["ciel"], 34, cw - 40) * 42 + 16
        if x["podklady"]:
            t = "Podklady: " + ", ".join(FN.get(f, f) for f in x["podklady"])
            E.append(T(cx, y, cw, 80, [P(t, 30, SLATE)]))
            y += est_lines(t, 30, cw - 40) * 38 + 16
        E.append(RECT(cx, y, cw, 3, LINE)); y += 24
        for i, t in enumerate(steps):
            n = est_lines(t, 36, cw - 120); h = max(52, n * 46)
            E += badge(cx + 24, y + 26, 48, str(i + 1), size=24)
            E.append(T(cx + 70, y + 4, cw - 76, h, [P(t, 36, INK)]))
            y += h + 18
    return "CONTENT", E

R_ = {"title": s_title, "section": s_section, "break": s_break, "end": s_end, "cards": s_cards,
      "compare": s_compare, "steps": s_steps, "table": s_tablesl, "matrix": s_matrix,
      "statement": s_statement, "agenda": s_agenda, "tools": s_tools, "checklist": s_checklist,
      "timeline": s_timeline, "exercise": s_exercise, "prompt": s_prompt, "exercise2": s_exercise2}

deck = []
for i, s in enumerate(S, 1):
    layout, els = R_[s["t"]](s)
    title, kicker = s.get("title", ""), s.get("kicker")
    if s["t"] == "exercise2":
        a_, b_ = EX[s["ex"][0]], EX[s["ex"][1]]
        title = s.get("title") or f"Cvičenia k modulu {s['ex'][0].split('.')[0].zfill(2)}"
        kicker = f"CVIČENIA {a_['id']} A {b_['id']}  ·  PROMPTY NA STRÁNKE S CVIČENIAMI"
    if s["t"] == "exercise":
        x = EX[s["ex"]]
        title, kicker = x["nazov"], f"CVIČENIE {x['id']}  ·  {x['cas']}  ·  MODUL {x['id'].split('.')[0].zfill(2)}"
    deck.append({"n": i, "layout": layout, "title": nb(title) if layout == "CONTENT" else "",
                 "kicker": kicker, "els": els, "note": s.get("note", ""), "kind": s["t"],
                 "label": s.get("title") or (EX[s["ex"]]["nazov"] if s["t"] == "exercise" else (title if s["t"] == "exercise2" else ""))})

json.dump({"course": COURSE, "colors": dict(INK=INK, SLATE=SLATE, SKY=SKY, SKYD=SKYD, SOFT=SOFT, TINT=TINT, LINE=LINE),
           "slides": deck}, open(OUTJ, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("slides:", len(deck))
