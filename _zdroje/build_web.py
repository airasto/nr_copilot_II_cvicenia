# -*- coding: utf-8 -*-
# python3 build_web.py logos_dir out_dir   -> out_dir/index.html (+ logá v out_dir/img)
import sys, os, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CDIR, LD, OUT = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
sys.path.insert(0, CDIR)
from ex_data import BLOCKS
import kurz_nastavenia as conf
os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
for n in ("logo_h_color.png", "logo_icon_color.png"):
    shutil.copy(os.path.join(LD, n), os.path.join(OUT, "img", n))
e = lambda s: html.escape(s or "")
SUB = os.path.join(OUT, "subory")
files = sorted(f for f in os.listdir(SUB) if not f.startswith(".")) if os.path.isdir(SUB) else []

def ex_html(x):
    pod = "".join(f'<a class="file" href="subory/{e(p)}" download>{e(p)}</a>' for p in x["podklady"])
    steps = "".join(f"<li>{e(t)}</li>" for t in x["postup"])
    sit = ""
    if x.get("situacie"):
        sit = '<ol class="sit">' + "".join(f"<li>{e(t)}</li>" for t in x["situacie"]) + "</ol>"
    prompt = ""
    if x.get("prompt"):
        pid = "p" + x["id"].replace(".", "_")
        prompt = (f'<div class="prompt"><div class="ph"><span>Prompt</span><button onclick="cp(\'{pid}\',this)">Kopírovať</button></div>'
                  f'<pre id="{pid}">{e(x["prompt"])}</pre></div>')
    alt = f'<div class="altx"><b>Ak funkciu nemáte</b><p>{e(x["alt"])}</p></div>' if x.get("alt") else ""
    kon = ""
    if x.get("kontrola"):
        kon = '<div class="kon"><b>Skontrolujte</b><ul>' + "".join(f"<li>{e(t)}</li>" for t in x["kontrola"]) + "</ul></div>"
    return (f'<article class="ex" id="c{x["id"]}"><header><span class="id">{e(x["id"])}</span><div><h3>{e(x["nazov"])}</h3>'
            f'<p class="goal">{e(x["ciel"])}</p></div><span class="time">{e(x["cas"])}</span></header>'
            f'{"<div class=files><b>Podklady:</b> "+pod+"</div>" if pod else ""}'
            f'<h4>Postup</h4><ol class="steps">{steps}</ol>{sit}{prompt}{alt}{kon}</article>')

nav = "".join(f'<a href="#b{b}"><span>{b.zfill(2)}</span>{e(t)}</a>' for b, t, _ in BLOCKS)
body = "".join(f'<section class="block" id="b{b}"><h2><span>{b.zfill(2)}</span><small>Modul {b.zfill(2)}</small>{e(t)}</h2>{"".join(ex_html(x) for x in lst)}</section>' for b, t, lst in BLOCKS)
flist = "".join(f'<a class="file" href="subory/{e(f)}" download>{e(f)}</a>' for f in files)

page = f"""<!doctype html><html lang="sk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cvičenia - {e(conf.COURSE)}</title>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{--slate:#5C6970;--cyan:#51BBE2;--dark:#3B4449;--tint:#EAF6FB;--soft:#F2F5F7;--mid:#7C878D}}
*{{box-sizing:border-box}}body{{margin:0;font-family:'Segoe UI','Fira Sans',system-ui,sans-serif;color:var(--dark);background:#fff;font-size:18px;line-height:1.5}}
.top{{padding:22px 24px 0;max-width:1080px;margin:auto}}.top img{{height:58px}}
.stripe{{position:relative;height:20px;margin:16px 0 0}}.stripe b{{position:absolute;left:0;right:0;top:6px;height:7px;background:var(--slate)}}.stripe i{{position:absolute;left:0;top:0;width:72px;height:20px;background:var(--cyan)}}
.hero{{max-width:1080px;margin:auto;padding:30px 24px 10px}}h1{{font-size:40px;line-height:1.15;margin:0 0 8px}}
.hero p{{color:var(--slate);font-size:20px;margin:0}}
.dl{{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0 6px}}
.btn{{display:inline-block;background:var(--cyan);color:#fff;text-decoration:none;font-weight:700;padding:12px 22px;border-radius:30px}}
.btn.alt{{background:var(--slate)}}
nav{{position:sticky;top:0;background:#fff;border-bottom:1px solid #E1E6E9;z-index:5}}
nav div{{max-width:1080px;margin:auto;padding:10px 24px;display:flex;gap:8px;overflow-x:auto}}
nav a{{white-space:nowrap;text-decoration:none;color:var(--dark);font-size:16px;padding:6px 12px;border-radius:20px;background:var(--soft)}}
nav a span{{color:var(--cyan);font-weight:700;margin-right:6px}}
main{{max-width:1080px;margin:auto;padding:10px 24px 60px}}
.block,.ex{{scroll-margin-top:70px}}.block h2{{font-size:28px;margin:44px 0 16px;display:flex;align-items:center;gap:14px}}
.block h2 small{{display:block;position:absolute;opacity:0}}.block h2 span{{background:var(--slate);color:#fff;width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px}}
.ex{{background:var(--soft);border-radius:14px;padding:26px 28px;margin-bottom:22px}}
.ex header{{display:flex;gap:18px;align-items:flex-start}}
.ex .id{{flex:none;background:var(--cyan);color:#fff;font-weight:700;font-size:24px;border-radius:12px;padding:10px 14px;min-width:70px;text-align:center}}
.ex h3{{margin:0;font-size:24px}}.goal{{margin:4px 0 0;color:var(--slate)}}
.time{{margin-left:auto;flex:none;background:#fff;border-radius:20px;padding:4px 14px;font-weight:700;color:var(--slate);font-size:16px}}
.files{{margin:18px 0 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
.file{{background:#fff;border:1px solid #D7DEE2;border-radius:8px;padding:5px 10px;font-size:15px;color:var(--dark);text-decoration:none}}.file:hover{{border-color:var(--cyan)}}
h4{{margin:20px 0 6px;font-size:18px;color:var(--cyan);letter-spacing:.5px;text-transform:uppercase}}
.steps,.sit{{margin:0;padding-left:24px}}.steps li,.sit li{{margin:4px 0}}.sit{{background:#fff;border-radius:10px;padding:14px 14px 14px 40px;margin-top:12px}}
.prompt{{margin-top:18px;background:#fff;border-radius:10px;border:1px solid #D7DEE2;overflow:hidden}}
.ph{{display:flex;justify-content:space-between;align-items:center;background:var(--tint);padding:8px 14px;font-weight:700;color:var(--slate)}}
.ph button{{border:0;background:var(--cyan);color:#fff;font-weight:700;border-radius:20px;padding:6px 16px;cursor:pointer;font-size:15px}}
pre{{margin:0;padding:14px 16px;white-space:pre-wrap;font-family:inherit;font-size:17px}}
.altx{{margin-top:16px;background:#fff;border:2px dashed #C9D3D8;border-radius:10px;padding:12px 18px}}.altx p{{margin:4px 0 0}}
.req{{background:var(--soft);border-radius:14px;padding:18px 24px;margin-top:16px}}.req ul{{margin:6px 0 0;padding-left:22px}}
.kon{{margin-top:16px;border-left:0;background:var(--tint);border-radius:10px;padding:12px 18px}}.kon ul{{margin:4px 0 0;padding-left:22px}}
.allfiles{{background:var(--tint);border-radius:14px;padding:22px 26px;margin-top:40px}}.allfiles .files{{margin-top:10px}}
.rule{{background:var(--slate);color:#fff;border-radius:14px;padding:18px 24px;margin-top:20px;font-size:19px}}
footer{{max-width:1080px;margin:auto;padding:20px 24px 40px;color:var(--mid);font-size:15px;display:flex;align-items:center;gap:14px}}footer img{{height:36px}}
@media(max-width:640px){{h1{{font-size:30px}}.ex header{{flex-wrap:wrap}}.time{{margin-left:0}}}}
</style></head><body>
<div class="top"><img src="img/logo_h_color.png" alt="IVIT - Inštitút vzdelávania informačných technológií"></div>
<div class="top" style="padding-top:0"><div class="stripe"><i></i><b></b></div></div>
<div class="hero"><h1>{e(conf.COURSE)}</h1>
<p>{e(conf.WEB_SUB)}</p>
<div class="dl">{"".join(f'<a class="btn{" alt" if i else ""}" href="{h}" download>{e(t)}</a>' for i,(t,h) in enumerate(conf.WEB_BTNS))}</div>
<div class="rule">{e(conf.WEB_RULE)}</div>{conf.WEB_EXTRA}</div>
<nav><div>{nav}</div></nav>
<main>{body}
<div class="allfiles" id="podklady"><h2 style="margin:0;font-size:24px">Všetky podklady</h2><div class="files">{flist}</div></div></main>
<footer><img src="img/logo_icon_color.png" alt="">IVIT - Inštitút vzdelávania informačných technológií · Nitra · lektor Ing. Rastislav Kozlík</footer>
<script>function cp(id,b){{navigator.clipboard.writeText(document.getElementById(id).innerText).then(()=>{{b.textContent='Skopírované';setTimeout(()=>b.textContent='Kopírovať',1500)}})}}</script>
</body></html>"""
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
print("web ok", len(files), "súborov")
