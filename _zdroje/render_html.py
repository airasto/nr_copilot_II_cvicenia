# -*- coding: utf-8 -*-
# python3 render_html.py deck.json logos_dir out.html  -> samostatná HTML prezentácia (logá vložené)
import json, sys, base64, html, os
DECK, LD, OUT = sys.argv[1:4]
D = json.load(open(DECK, encoding="utf-8"))
C = D["colors"]
e = html.escape
def b64(n): return "data:image/png;base64," + base64.b64encode(open(os.path.join(LD, n), "rb").read()).decode()
IMG = {n: b64(n) for n in ("logo_h_color.png", "logo_h_white.png", "logo_icon_color.png", "logo_icon_white.png")}

def box(x): return f'left:{x["x"]}px;top:{x["y"]}px;width:{x["w"]}px;height:{x["h"]}px;'

def text(el):
    ps = []
    for p in el["paras"]:
        rs = "".join(
            f'<span style="font-size:{r.get("size",38)}px;color:#{r.get("color",C["INK"])};'
            f'font-weight:{700 if r.get("bold") else 400};{"font-style:italic;" if r.get("italic") else ""}">{e(r["t"])}</span>'
            for r in p["runs"])
        cls = ' class="b"' if p.get("bullet") else ""
        ps.append(f'<p{cls} style="text-align:{p.get("align","left")};margin:0 0 {p.get("after",0)}px">{rs}</p>')
    jc = {"top": "flex-start", "middle": "center", "bottom": "flex-end"}[el.get("valign", "top")]
    return f'<div class="t" style="{box(el)}justify-content:{jc}">{"".join(ps)}</div>'

def el_html(el):
    t = el["type"]
    if t == "rect":
        bd = f'border:{el["lw"]}px solid #{el["line"]};' if el.get("line") else ""
        return f'<div class="r" style="{box(el)}background:#{el["fill"]};border-radius:{el.get("radius",0)}px;{bd}"></div>'
    if t == "ellipse":
        bg = f'background:#{el["fill"]};' if el.get("fill") else ""
        bd = f'border:{el["lw"]}px solid #{el["line"]};' if el.get("line") else ""
        return f'<div class="r" style="{box(el)}border-radius:50%;{bg}{bd}"></div>'
    if t == "img":
        return f'<img class="r" style="{box(el)}" src="{IMG[el["src"]]}" alt="">'
    if t == "text":
        return text(el)
    if t == "table":
        cols = "".join(f'<col style="width:{w}px">' for w in el["colw"])
        head = "".join(f"<th>{e(h)}</th>" for h in el["head"])
        body = ""
        for i, r in enumerate(el["rows"]):
            cls = ' class="hi"' if i == el["hi"] else (' class="alt"' if i % 2 else "")
            body += f"<tr{cls}>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>"
        return (f'<table class="tb" style="left:{el["x"]}px;top:{el["y"]}px;width:{el["w"]}px;font-size:{el["fs"]}px">'
                f'<colgroup>{cols}</colgroup><tr style="height:{el["rh"]}px">{head}</tr>'
                + body.replace("<tr", f'<tr style="height:{el["rh"]}px"', ) + "</table>")
    return ""

def frame(s):
    lay = s["layout"]
    inner = "".join(el_html(x) for x in s["els"])
    chrome = ""
    if lay == "CONTENT":
        chrome = (f'<div class="bar"></div><div class="tab">{s["n"]}</div>'
                  f'<div class="t ttl" style="justify-content:flex-end">{e(s["title"])}</div>'
                  + (f'<div class="kick">{e(s["kicker"])}</div>' if s.get("kicker") else "")
                  + f'<div class="foot">{e(D["course"])}</div><img class="lg" src="{IMG["logo_icon_color.png"]}" alt="IVIT">')
    elif lay == "SECTION":
        chrome = f'<div class="bar" style="background:#6E7C83"></div><div class="tab">{s["n"]}</div><img class="lg" src="{IMG["logo_icon_white.png"]}" alt="IVIT">'
    elif lay == "BREAK":
        chrome = f'<img class="lg" src="{IMG["logo_icon_white.png"]}" alt="IVIT">'
    return f'<section class="slide L-{lay}" data-note="{e(s["note"])}">{inner}{chrome}</section>'

slides = "".join(frame(s) for s in D["slides"])
page = f"""<!doctype html><html lang="sk"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(D["course"])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{--ink:#{C["INK"]};--slate:#{C["SLATE"]};--sky:#{C["SKY"]};--skyd:#{C["SKYD"]}}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{height:100%;background:#1F2528;overflow:hidden;font-family:'Segoe UI','Fira Sans',system-ui,sans-serif}}
#stage{{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:center center}}
.slide{{position:absolute;inset:0;width:1920px;height:1080px;background:#fff;overflow:hidden;display:none}}
.slide.on{{display:block}}
.L-SECTION,.L-END{{background:#{C["SLATE"]}}}.L-BREAK{{background:#{C["SKY"]}}}
.r,.t,.tb{{position:absolute}}
.t{{display:flex;flex-direction:column;line-height:1.18}}.t p.b{{position:relative;padding-left:44px}}.t p.b:before{{content:'';position:absolute;left:4px;top:.42em;width:20px;height:20px;border-radius:50%;background:var(--sky)}}
.bar{{position:absolute;left:0;top:212px;width:1920px;height:14px;background:var(--slate)}}
.tab{{position:absolute;left:0;top:200px;width:150px;height:38px;background:var(--sky);color:#fff;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center}}
.ttl{{left:120px;top:60px;width:1560px;height:124px;font-size:64px;font-weight:700;color:var(--ink);line-height:1.1}}
.kick{{position:absolute;left:120px;top:34px;height:40px;display:flex;align-items:center;font-size:28px;font-weight:700;color:var(--skyd);letter-spacing:1px}}
.foot{{position:absolute;left:120px;top:980px;height:40px;display:flex;align-items:center;font-size:26px;color:#7D898F}}
.lg{{position:absolute;left:1736px;top:962px;width:64px;height:64px}}
.tb{{border-collapse:collapse;table-layout:fixed;color:var(--ink);line-height:1.2}}
.tb th{{background:var(--slate);color:#fff;text-align:left;padding:10px 22px;border:2px solid #{C["LINE"]}}}
.tb td{{padding:10px 22px;border:2px solid #{C["LINE"]};background:#fff}}.tb td:first-child{{font-weight:700}}
.tb tr.alt td{{background:#{C["SOFT"]}}}.tb tr.hi td{{background:#{C["TINT"]};font-weight:700}}
#ui{{position:fixed;right:14px;bottom:10px;color:#9AA6AC;font:13px 'Segoe UI',sans-serif;user-select:none;opacity:.25;transition:opacity .2s}}
#ui:hover{{opacity:1}}#ui button{{background:#2E373C;color:#fff;border:0;border-radius:6px;padding:5px 10px;margin-left:4px;cursor:pointer}}
#notes{{position:fixed;left:0;right:0;bottom:0;max-height:34vh;overflow:auto;background:rgba(20,25,28,.94);color:#E8EDEF;
  font:20px/1.45 'Segoe UI',sans-serif;padding:16px 28px 40px;display:none;border-top:4px solid var(--sky)}}
#notes.on{{display:block}}#notes b{{color:var(--sky)}}
@media print{{html,body{{overflow:visible;background:#fff}}#stage{{position:static;transform:none!important}}
  .slide{{display:block;position:relative;page-break-after:always}}#ui,#notes{{display:none!important}}@page{{size:1920px 1080px;margin:0}}}}
</style></head><body>
<div id="stage">{slides}</div>
<div id="notes"></div>
<div id="ui"><span id="cnt"></span><button onclick="go(-1)">‹</button><button onclick="go(1)">›</button><button onclick="tn()">Poznámky (N)</button><button onclick="fs()">Celá obrazovka (F)</button></div>
<script>
const S=[...document.querySelectorAll('.slide')],st=document.getElementById('stage'),nt=document.getElementById('notes');let i=0;
function fit(){{const k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform=`translate(-50%,-50%) scale(${{k}})`}}
function show(n){{i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>s.classList.toggle('on',j===i));
 document.getElementById('cnt').textContent=(i+1)+' / '+S.length;nt.innerHTML='<b>Snímka '+(i+1)+'</b><br>'+(S[i].dataset.note||'—');
 try{{history.replaceState(null,'','#'+(i+1))}}catch(e){{}}}}
function go(d){{show(i+d)}}function tn(){{nt.classList.toggle('on')}}
function fs(){{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}}
addEventListener('keydown',ev=>{{if(['ArrowRight','PageDown',' ','Enter'].includes(ev.key)){{ev.preventDefault();go(1)}}
 else if(['ArrowLeft','PageUp','Backspace'].includes(ev.key)){{ev.preventDefault();go(-1)}}
 else if(ev.key==='Home')show(0);else if(ev.key==='End')show(S.length-1);
 else if(ev.key==='n'||ev.key==='N')tn();else if(ev.key==='f'||ev.key==='F')fs()}});
st.addEventListener('click',ev=>{{go(ev.clientX<innerWidth/3?-1:1)}});
addEventListener('resize',fit);fit();show((parseInt(location.hash.slice(1))||1)-1);
</script></body></html>"""
open(OUT, "w", encoding="utf-8").write(page)
print("html ok", len(D["slides"]))
