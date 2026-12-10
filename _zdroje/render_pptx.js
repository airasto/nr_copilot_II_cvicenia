// node render_pptx.js deck.json logos_dir out.pptx
const pptxgen = require("pptxgenjs");
const fs = require("fs"), path = require("path");
const [, , DECK, LD, OUT] = process.argv;
const D = JSON.parse(fs.readFileSync(DECK, "utf8"));
const C = D.colors;
const FONT = "Segoe UI";
const I = (px) => +(px / 144).toFixed(4);   // 1920 px = 13.333 in
const PT = (px) => +(px / 2).toFixed(1);    // 1 px = 0.5 pt
const img = (n) => path.join(LD, n);

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.author = "Ing. Rastislav Kozlík";
pres.company = "IVIT - Inštitút vzdelávania informačných technológií";
pres.title = D.course;
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };

// ---------- rozloženia (layouts)
pres.defineSlideMaster({
  title: "IVIT_OBSAH",
  background: { color: "FFFFFF" },
  objects: [
    { rect: { x: 0, y: I(212), w: I(1920), h: I(14), fill: { color: C.SLATE }, line: { type: "none" } } },
    { rect: { x: 0, y: I(200), w: I(150), h: I(38), fill: { color: C.SKY }, line: { type: "none" } } },
    { image: { x: I(1736), y: I(962), w: I(64), h: I(64), path: img("logo_icon_color.png") } },
    { text: { text: D.course, options: { x: I(120), y: I(980), w: I(1200), h: I(40), fontFace: FONT, lang: "sk-SK", fontSize: 13, color: "7D898F", margin: 0, valign: "middle" } } },
    { placeholder: { options: { name: "title", type: "title", x: I(120), y: I(60), w: I(1560), h: I(124), fontFace: FONT, lang: "sk-SK", fontSize: 32, bold: true, color: C.INK, valign: "bottom", align: "left", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({ title: "IVIT_UVOD", background: { color: "FFFFFF" }, objects: [] });
pres.defineSlideMaster({
  title: "IVIT_BLOK", background: { color: C.SLATE },
  objects: [
    { rect: { x: 0, y: I(212), w: I(1920), h: I(14), fill: { color: "6E7C83" }, line: { type: "none" } } },
    { rect: { x: 0, y: I(200), w: I(150), h: I(38), fill: { color: C.SKY }, line: { type: "none" } } },
    { image: { x: I(1736), y: I(962), w: I(64), h: I(64), path: img("logo_icon_white.png") } },
  ],
});
pres.defineSlideMaster({
  title: "IVIT_PRESTAVKA", background: { color: C.SKY },
  objects: [{ image: { x: I(1736), y: I(962), w: I(64), h: I(64), path: img("logo_icon_white.png") } }],
});
pres.defineSlideMaster({ title: "IVIT_ZAVER", background: { color: C.SLATE }, objects: [] });
const MASTER = { CONTENT: "IVIT_OBSAH", TITLE: "IVIT_UVOD", SECTION: "IVIT_BLOK", BREAK: "IVIT_PRESTAVKA", END: "IVIT_ZAVER" };

function runs(paras) {
  const out = [];
  paras.forEach((p, pi) => {
    p.runs.forEach((r, ri) => {
      const last = ri === p.runs.length - 1;
      out.push({
        text: r.t,
        options: {
          fontSize: PT(r.size || 38), color: r.color || C.INK, bold: !!r.bold, italic: !!r.italic,
          align: p.align || "left", paraSpaceAfter: PT(p.after || 0),
          ...(p.bullet ? { bullet: { code: "25CF", indent: 22 } } : {}),
          breakLine: last && pi < paras.length - 1,
        },
      });
    });
  });
  return out;
}

let curSection = "Úvod";
pres.addSection({ title: curSection });
D.slides.forEach((s) => {
  if (s.kind === "section") { curSection = s.label; pres.addSection({ title: curSection }); }
  if (s.kind === "end") { curSection = "Záver"; pres.addSection({ title: curSection }); }
  const sl = pres.addSlide({ masterName: MASTER[s.layout], sectionTitle: curSection });
  if (s.layout === "CONTENT" || s.layout === "SECTION")
    sl.addText(String(s.n), { x: 0, y: I(200), w: I(150), h: I(38), fontFace: FONT, lang: "sk-SK", fontSize: 13, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, isTextBox: true });
  if (s.layout === "CONTENT") {
    sl.addText(s.title, { placeholder: "title", align: "left" });
    if (s.kicker) sl.addText(s.kicker, { x: I(120), y: I(34), w: I(1200), h: I(40), fontFace: FONT, lang: "sk-SK", fontSize: 14, bold: true, color: C.SKYD, margin: 0, valign: "middle", isTextBox: true, charSpacing: 1 });
  }
  for (const e of s.els) {
    if (e.type === "rect") {
      const o = { x: I(e.x), y: I(e.y), w: I(e.w), h: I(e.h), fill: { color: e.fill }, line: e.line ? { color: e.line, width: PT(e.lw) } : { type: "none" } };
      if (e.radius) sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { ...o, rectRadius: Math.min(0.5, e.radius / Math.min(e.w, e.h)) });
      else sl.addShape(pres.shapes.RECTANGLE, o);
    } else if (e.type === "ellipse") {
      sl.addShape(pres.shapes.OVAL, {
        x: I(e.x), y: I(e.y), w: I(e.w), h: I(e.h),
        fill: e.fill ? { color: e.fill } : { type: "none" },
        line: e.line ? { color: e.line, width: PT(e.lw) } : { type: "none" },
      });
    } else if (e.type === "img") {
      sl.addImage({ path: img(e.src), x: I(e.x), y: I(e.y), w: I(e.w), h: I(e.h) });
    } else if (e.type === "text") {
      sl.addText(runs(e.paras), { x: I(e.x), y: I(e.y), w: I(e.w), h: I(e.h), fontFace: FONT, lang: "sk-SK", margin: 0, valign: e.valign || "top", lineSpacingMultiple: 1.1, isTextBox: true, fit: "none" });
    } else if (e.type === "table") {
      const fs = PT(e.fs);
      const rows = [];
      rows.push(e.head.map((h) => ({ text: h, options: { bold: true, color: "FFFFFF", fill: { color: C.SLATE }, fontSize: fs, fontFace: FONT, lang: "sk-SK", valign: "middle" } })));
      e.rows.forEach((r, ri) => {
        const hi = ri === e.hi;
        rows.push(r.map((c, ci) => ({ text: c, options: { bold: hi || ci === 0, color: C.INK, fill: { color: hi ? C.TINT : (ri % 2 ? C.SOFT : "FFFFFF") }, fontSize: fs, fontFace: FONT, lang: "sk-SK", valign: "middle" } })));
      });
      sl.addTable(rows, {
        x: I(e.x), y: I(e.y), w: I(e.w), colW: e.colw.map(I), rowH: I(e.rh),
        border: { type: "solid", pt: 1, color: C.LINE }, margin: 10,
      });
    }
  }
  if (s.note) sl.addNotes(s.note);
});

pres.writeFile({ fileName: OUT }).then(() => console.log("pptx ok", OUT));
