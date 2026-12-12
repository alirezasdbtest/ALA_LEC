
  // ===== 13. Results =====
  pres.addSection({ title: 'نتایج' });
  s = newSlide('CONTENT', 'نتایج', 'نتایج: ALA در برابر ۱۷ رقیب');
  const names = ['ALA', 'LSHADE-SPACMA', 'GAEFA-HK', 'LSHADE', 'DMO', 'DO', 'PSO', 'MFO'];
  const vals = [1.7241, 2.5172, 4.1724, 4.3103, 6.8966, 7.4828, 7.9655, 8.4138];
  s.addChart(pres.charts.BAR, [{ name: 'Friedman rank', labels: names, values: vals }], { x: L, y: 2.0, w: 7.4, h: 4.3, barDir: 'bar', barGapWidthPct: 45,
    chartColors: [HEX.org, HEX.deep, HEX.deep, HEX.deep, HEX.deep, HEX.deep, HEX.deep, HEX.deep], showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0.00', dataLabelFontSize: 13, dataLabelFontFace: '+mn-lt', dataLabelColor: HEX.ink,
    catAxisOrientation: 'maxMin', catAxisLabelFontSize: 13, catAxisLabelFontFace: '+mn-lt', catAxisLabelColor: HEX.ink, valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 10, valGridLine: { style: 'none' }, catGridLine: { style: 'none' }, showLegend: false, showTitle: false });
  tx(s, 'میانگین رتبه‌ی فریدمن · ۱۰ بُعد · کمتر = بهتر', { x: L, y: 1.55, w: 7.4, h: 0.4, fontSize: 15, bold: true, color: C.accent3 });
  tx(s, 'در ۱۰ بُعد، ALA در ۱۴ تابع از ۲۹ تابع بهترین بود.', { x: L, y: 6.4, w: 7.4, h: 0.4, fontSize: 14, color: C.accent3, bold: true });
  const tiles = [['1.7241', '۱۰ بُعد'], ['2.1034', '۳۰ بُعد'], ['2.7241', '۵۰ بُعد'], ['2.9310', '۱۰۰ بُعد'], ['2.1667', 'مجموعه‌ی دوم (۱۲ تابع)'], ['۴۱', 'تابع محک در کل']];
  tiles.forEach((t, i) => { const x = R - 2.1 - (i % 2) * 2.33, y = 1.65 + Math.floor(i / 2) * 1.7; card(s, x, y, 2.1, 1.5, i === 0 ? WARM : 'FFFFFF');
    tx(s, t[0], { x, y: y + 0.15, w: 2.1, h: 0.75, fontSize: 30, bold: true, align: 'center', valign: 'middle', rtlMode: i === 5, color: i === 0 ? C.accent2 : C.accent3 });
    tx(s, t[1], { x: x + 0.1, y: y + 0.95, w: 1.9, h: 0.45, fontSize: 13, align: 'center' }); });
  tx(s, 'اعداد کارت‌ها: میانگین رتبه‌ی فریدمن ALA (رتبه‌ی ۱ در هر بُعد).', { x: 8.3, y: 6.75, w: 4.43, h: 0.3, fontSize: 11, color: C.accent3 });
  s.addNotes('⏱ ۱ دقیقه و ۱۵ ثانیه — ALA با ۱۷ الگوریتم دیگر روی دو مجموعه‌ی استاندارد (CEC2017 و CEC2022) مقایسه شده، از جمله الگوریتم‌های قهرمان مسابقات مثل LSHADE-SPACMA. معیار، میانگین رتبه‌ی فریدمن است: عدد کمتر یعنی بهتر. ALA در ابعاد ۱۰، ۳۰، ۵۰ و ۱۰۰ همه‌جا اول است، با رتبه‌ی ۱٫۷۲ تا ۲٫۹۳. نکته‌ی صادقانه: با بزرگ شدن بُعد رتبه کمی بدتر می‌شود، و ALA همه‌ی توابع را نبرده (۱۴ از ۲۹ در ۱۰ بُعد).');

  // ===== 14. Engineering =====
  s = newSlide('CONTENT', 'نتایج', 'از آزمایشگاه تا مسئله‌های مهندسی واقعی');
  const hd = { bold: true, color: 'FFFFFF', fill: { color: HEX.deep }, align: 'right', fontSize: 14, valign: 'middle', rtlMode: true, lang: 'fa-IR' };
  const rowsT = [['تیر طره‌ای', '1.33996', 'اول'], ['کاهنده‌ی سرعت', '2994.4711', 'اول (هم‌رتبه با GAEFA-HK)'], ['مخزن تحت فشار', '5885.3375', 'اول'],
    ['گریپر ربات', '2.6021', 'اول · ۱۱٫۴۲٪ بهتر از نفر دوم'], ['قرقره‌ی پله‌ای', '16.0903', 'اول'], ['برخورد جانبی خودرو', '22.84238', 'اول'], ['ستون لوله‌ای', '26.486361', 'اول']];
  const tbl = [[{ text: 'رتبه', options: hd }, { text: 'کمینه‌ی ALA', options: Object.assign({}, hd, { align: 'center' }) }, { text: 'مسئله', options: hd }]];
  rowsT.forEach((r, i) => { const f = i % 2 ? { color: 'FFF3DC' } : { color: 'FFFFFF' };
    tbl.push([{ text: r[2], options: { align: 'right', fontSize: 13, color: C.text1, fill: f, valign: 'middle', rtlMode: true, lang: 'fa-IR' } },
              { text: r[1], options: { align: 'center', fontSize: 15, bold: true, color: C.accent3, fill: f, valign: 'middle', rtlMode: false } },
              { text: r[0], options: { align: 'right', fontSize: 14, color: C.text1, fill: f, valign: 'middle', rtlMode: true, lang: 'fa-IR' } }]); });
  s.addTable(tbl, { x: L, y: 1.65, w: 7.55, colW: [2.95, 1.6, 3.0], rowH: 0.5, border: { type: 'solid', pt: 0.5, color: LINE } });
  tx(s, 'سه مسئله‌ی دیگر (پیستون، بلبرینگ، کلاچ) هم با نتیجه‌ی مساوی در رتبه‌ی اول‌اند؛ مجموعاً ۱۰ مسئله‌ی مهندسی.', { x: L, y: 5.85, w: 7.55, h: 0.8, fontSize: 14, color: C.accent3 });
  const eng = [[I.sun, C.accent4, 'پارامتریابی سلول خورشیدی', 'کمترین خطا در هر سه مدل (تک‌دیودی، دودیودی و ماژول): خطای مدل تک‌دیودی حدود ۰٫۰۰۰۷۷'],
               [I.sliders, C.accent1, 'تنظیم کنترلر FOPID', 'خطای کنترل ۵۵٪ کمتر از نفر دوم و پاسخ تقریباً بدون فراجهش']];
  eng.forEach((e, i) => { const y = 1.65 + i * 2.6; card(s, 8.45, y, 4.28, 2.4); badge(s, e[0], R - 0.95, y + 0.2, 0.75, e[1]);
    tx(s, e[2], { x: 8.55, y: y + 0.28, w: 3.0, h: 0.6, fontSize: 17, bold: true, valign: 'middle' });
    tx(s, e[3], { x: 8.7, y: y + 1.0, w: 3.85, h: 1.3, fontSize: 15 }); });
  s.addNotes('⏱ ۱ دقیقه — ده مسئله‌ی مهندسی کلاسیک: تیر، مخزن تحت فشار، چرخ‌دنده، گریپر ربات و… ALA در همه اول یا هم‌رتبه‌ی اول است. دو کاربرد عملی‌تر: برآورد پارامترهای پنل خورشیدی از داده‌های جریان–ولتاژ (کمترین خطا در هر سه مدل)، و تنظیم کنترلر FOPID که خطای کنترل (ITAE) را ۵۵٪ نسبت به نفر دوم کم کرد و پاسخ پله تقریباً بدون فراجهش دارد.');

  // ===== 15. Limits =====
  pres.addSection({ title: 'جمع‌بندی' });
  s = newSlide('CONTENT', 'جمع‌بندی', 'نگاه نقادانه: ALA کجا ضعیف است؟');
  const lim = [[I.sliders, C.accent2, 'حساس به پارامتر', 'احتمال تعویض مهاجرت و حفر (۳۰٪) با آزمایش انتخاب شده؛ مسئله‌ی جدید ممکن است تنظیم مجدد بخواهد'],
               [I.trophy, C.accent2, 'همیشه برنده نیست', 'در ۱۰ بُعد روی دو تابع (F1 و F30) اول نیست؛ LSHADE-SPACMA در توابع هیبرید قوی‌تر بود'],
               [I.lock, C.accent1, 'ضمانت نظری ندارد', 'اثبات همگرایی و کران عملکرد وجود ندارد؛ فقط شواهد تجربی'],
               [I.proj, C.accent1, 'شباهت به PSO و DE', 'خود مقاله می‌پذیرد ساختار برخی معادله‌ها شبیه آن‌هاست؛ استعاره‌ی زیستی با سازوکار کاملاً نو یکی نیست'],
               [I.search, C.accent4, 'شرایط مقایسه', 'همه با ۳۰ لمینگ و ۵۰۰ تکرار سنجیده شده‌اند، نه با تعداد یکسان ارزیابی تابع']];
  lim.forEach((e, i) => { const x = i % 2 === 0 ? R - 5.95 : L, y = 1.6 + Math.floor(i / 2) * 1.8; card(s, x, y, 5.95, 1.65); badge(s, e[0], x + 5.95 - 0.85, y + 0.2, 0.66, e[1]);
    tx(s, e[2], { x: x + 0.2, y: y + 0.18, w: 4.4, h: 0.5, fontSize: 18, bold: true, valign: 'middle' });
    tx(s, e[3], { x: x + 0.25, y: y + 0.75, w: 5.45, h: 0.85, fontSize: 14.5 }); });
  card(s, L, 5.2, 5.95, 1.65, WARM);
  badge(s, I.scale, L + 5.95 - 0.85, 5.4, 0.66, C.accent4);
  tx(s, 'قضیه‌ی «ناهار مجانی نیست»', { x: L + 0.2, y: 5.38, w: 4.4, h: 0.5, fontSize: 18, bold: true, color: C.accent2, valign: 'middle' });
  tx(s, 'هیچ الگوریتمی روی همه‌ی مسئله‌ها بهترین نیست؛ باید روی مسئله‌ی خودتان آزمایش کنید.', { x: L + 0.25, y: 5.95, w: 5.45, h: 0.85, fontSize: 14.5 });
  s.addNotes('⏱ ۱ دقیقه — بررسی منصفانه. ALA به پارامتر حساس است، روی بعضی توابع مثل F1 و F30 اول نیست، اثبات نظری همگرایی ندارد، و معادله‌هایش از نظر ساختار شبیه PSO و DE است؛ خود نویسندگان هم این را می‌پذیرند. همچنین مقایسه‌ها با تعداد تکرار یکسان انجام شده نه تعداد ارزیابی تابع. در عمل، طبق قضیه‌ی «ناهار مجانی نیست»، باید روی مسئله‌ی خودتان چند الگوریتم را امتحان کنید.');

  // ===== 16. Closing =====
  s = newSlide('CONTENT', 'جمع‌بندی', 'پیام‌های ماندگار');
  const tk = [[C.accent1, 'طبیعت یک چرخه‌ی ساده دارد: جمعیت، انتخاب، تغییر تصادفی؛ ALA همان را با رفتار لمینگ‌ها بازآفرینی می‌کند'], [C.accent2, 'تعادل اکتشاف و بهره‌برداری با یک متغیر ساده مدیریت می‌شود: انرژی'], [C.accent4, 'نتایج قوی روی ۴۱ تابع محک و مسئله‌های واقعی؛ اما با نگاه نقادانه — ناهار مجانی نیست!']];
  tk.forEach((t, i) => { const y = 1.7 + i * 1.35; card(s, L, y, FW, 1.15, i === 1 ? WARM : MINT, 'takeaway');
    s.addShape(pres.shapes.OVAL, { x: R - 0.95, y: y + 0.22, w: 0.72, h: 0.72, fill: { color: t[0] }, line: { color: t[0], width: 0 }, objectName: 'num-bg' });
    s.addText(faN(i + 1), { x: R - 0.95, y: y + 0.22, w: 0.72, h: 0.72, align: 'center', valign: 'middle', fontSize: 22, bold: true, color: 'FFFFFF', margin: 0, isTextBox: true, rtlMode: true, lang: 'fa-IR' });
    tx(s, t[1], { x: L + 0.3, y, w: 10.4, h: 1.15, fontSize: 20, valign: 'middle' }); });
  tx(s, 'سؤال دارید؟', { x: 6.8, y: 5.85, w: 5.93, h: 0.9, fontSize: 40, bold: true, color: C.accent1, valign: 'middle' });
  badge(s, I.github, L, 5.95, 0.7, C.accent3);
  lt(s, 'github.com/StevenShaw98/Artificial-Lemming-Algorithm', { x: L + 0.85, y: 5.95, w: 5.6, h: 0.7, fontSize: 14, color: C.accent3 });
  s.addNotes('⏱ ۳۰ ثانیه + پرسش و پاسخ — سه پیام: ۱) تکامل یک چرخه‌ی ساده است و ALA همان را با لمینگ‌ها بازآفرینی می‌کند؛ ۲) انرژی تعادل اکتشاف/بهره‌برداری را کنترل می‌کند؛ ۳) نتایج خوب ولی نه جادویی. کد منبع‌باز است و می‌توانید روی مسئله‌ی خودتان امتحان کنید. ممنون از توجه شما.');

  await pres.writeFile({ fileName: 'ALA_presentation_light.pptx' });
  await applyTheme('ALA_presentation_light.pptx', THEME);
  require('child_process').execSync('python3 patch_theme.py ALA_presentation_light.pptx');
  console.log('done', slideNo);
})();
