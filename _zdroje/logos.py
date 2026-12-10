# python3 logos.py ivit_dizajn_manual.pdf out_dir  -> logá IVIT (farebné, biele, ikona) z 2. strany manuálu
import sys, os, subprocess
from PIL import Image
pdf, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
subprocess.run(["pdftocairo", "-png", "-transp", "-r", "600", "-f", "2", "-l", "2", pdf, os.path.join(out, "_p")], check=True)
src = [f for f in os.listdir(out) if f.startswith("_p")][0]
im = Image.open(os.path.join(out, src)).convert("RGBA"); s = 600 / 70
def crop(b):
    c = im.crop([int(v * s) for v in b]); return c.crop(c.getbbox())
def white(img):
    img = img.copy(); px = img.load()
    for x in range(img.width):
        for y in range(img.height):
            r, g, b, a = px[x, y]
            if a and not (b > r + 40): px[x, y] = (255, 255, 255, min(255, int(a * 1.5)))
    return img
h, ic = crop((130, 45, 360, 160)), crop((130, 45, 250, 160))
h.save(os.path.join(out, "logo_h_color.png")); ic.save(os.path.join(out, "logo_icon_color.png"))
white(h).save(os.path.join(out, "logo_h_white.png")); white(ic).save(os.path.join(out, "logo_icon_white.png"))
os.rename(os.path.join(out, src), os.path.join(out, "_manual_p2.png")); print("logá ok", h.size)
