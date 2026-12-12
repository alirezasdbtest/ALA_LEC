const pptxgen = require('pptxgenjs');
const React = require('react'); const RDS = require('react-dom/server'); const sharp = require('sharp');
const fa = require('react-icons/fa'), fa6 = require('react-icons/fa6'), gi = require('react-icons/gi');
const SKILL = '/root/.claude/skills/synced/0648a930-4963-4ec3-8788-e559c7412939_e42ed4d3-3828-456b-8e9c-0e5e4bca757e/pptx';
const { applyTheme } = require(SKILL + '/scripts/apply_theme.js');
const A = '../assets/';
const FONT = 'Tahoma';                                   // Persian-capable font present on Windows and macOS

const THEME = { name: 'ALA Tundra Light', headFontFace: FONT, bodyFontFace: FONT,
  colors: { dk1:'12263A', lt1:'FFFFFF', dk2:'1C6E8C', lt2:'E3F4F1', accent1:'1FA89B', accent2:'F28C0F',
            accent3:'1C6E8C', accent4:'E0A800', accent5:'D9502B', accent6:'7B8D9C', hlink:'1C6E8C', folHlink:'7B8D9C' } };
const HEX = { ink:'12263A', teal:'1FA89B', org:'F28C0F', deep:'1C6E8C' };
const BG = 'FFFBF3', MINT = 'E3F4F1', WARM = 'FFEFD0', LINE = 'E4DCCB';

const pres = new pptxgen(); pres.layout = 'LAYOUT_WIDE'; pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
pres.title = 'الگوریتم لمینگ مصنوعی (ALA)'; pres.author = 'ALA seminar';
const C = pres.SchemeColor;
const faN = s => String(s).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]).replace(/\./g, '٫');
const R = 12.73, L = 0.6, FW = 12.13;

async function icon(Comp, color = '#12263A') {
  const svg = RDS.renderToStaticMarkup(React.createElement(Comp, { color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer(); return 'image/png;base64,' + buf.toString('base64');
}
const foot = { text: { text: 'ALA · Artificial Lemming Algorithm', options: { x: L, y: 7.0, w: 4, h: 0.3, fontSize: 11, color: C.accent6, align: 'left', fontFace: FONT } } };
const sn = { x: R - 0.6, y: 7.0, w: 0.6, h: 0.3, color: C.accent6, fontSize: 11, align: 'right' };
pres.defineSlideMaster({ title: 'LIGHT', background: { color: BG }, objects: [foot], slideNumber: sn });
pres.defineSlideMaster({ title: 'CONTENT', background: { color: BG },
  objects: [{ placeholder: { options: { name: 'title', type: 'title', x: L, y: 0.4, w: FW, h: 1.0, fontSize: 32, bold: true, color: C.text1, align: 'right', valign: 'middle', margin: 0 }, text: '' } }, foot],
  slideNumber: sn });

// ---------- helpers ----------
// Persian / RTL text, right aligned
function tx(s, text, o = {}) {
  s.addText(text, Object.assign({ isTextBox: true, rtlMode: true, lang: 'fa-IR', align: 'right', valign: 'top', margin: 0, fontSize: 16, color: C.text1 }, o));
}
// Latin / LTR text, left aligned (own box, so it never mixes into a Persian paragraph)
function lt(s, text, o = {}) {
  s.addText(text, Object.assign({ isTextBox: true, rtlMode: false, lang: 'en-US', align: 'left', valign: 'middle', margin: 0, fontSize: 13, color: C.accent3 }, o));
}
function card(s, x, y, w, h, fill = 'FFFFFF', name = 'card') {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.14, fill: { color: fill }, line: { color: fill === 'FFFFFF' ? LINE : fill, width: fill === 'FFFFFF' ? 0.75 : 0 }, objectName: name,
    shadow: { type: 'outer', color: '8A6D3B', blur: 8, offset: 2, angle: 90, opacity: 0.10 } });
}
function badge(s, ic, x, y, d, fill) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill, width: 0 }, objectName: 'icon-bg' });
  const p = d * 0.26; s.addImage({ data: ic, x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p, objectName: 'icon' });
}
function numBadge(s, n, x, y, d, fill) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill, width: 0 }, objectName: 'num-bg' });
  s.addText(faN(n), { x, y, w: d, h: d, align: 'center', valign: 'middle', fontSize: 16, bold: true, color: 'FFFFFF', margin: 0, isTextBox: true, rtlMode: true, lang: 'fa-IR' });
}
function pill(s, text, x, y, w, h, fill, color = 'FFFFFF', size = 14, ltr = false) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: h / 2, fill: { color: fill }, line: { color: fill, width: 0 }, objectName: 'pill' });
  s.addText(text, { x, y, w, h, align: 'center', valign: 'middle', fontSize: size, bold: true, color, margin: 0, isTextBox: true, rtlMode: !ltr, lang: ltr ? 'en-US' : 'fa-IR' });
}
let slideNo = 0;
function newSlide(layout, section, title) {
  const s = pres.addSlide({ masterName: layout, sectionTitle: section }); slideNo++;
  if (title) s.addText(title, { placeholder: 'title', rtlMode: true, lang: 'fa-IR' });
  return s;
}
