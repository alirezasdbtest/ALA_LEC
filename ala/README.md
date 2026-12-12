<div dir="rtl">

# الگوریتم لمینگ مصنوعی (ALA)

**وقتی موش‌های قطبی به ما بهینه‌سازی یاد می‌دهند.**
ارائه فرمول‌ها، شبیه‌سازی، ویدیو و پیوست‌های تکمیلی، همه در همین مخزن.

ارائه‌دهنده: علیرضا سعیدی · استاد راهنما: دکتر بصیری · نیم‌سال پاییز ۲۰۲۶

مقاله‌ی مرجع: Xiao, Cui, Abu Khurma, Castillo. *Artificial lemming algorithm (ALA)*. Artificial Intelligence Review, 2025, 58:84.
## سایت بازی
**https://lemmingalgogame.alirezasaidi13802001.workers.dev/**
## ویدیو

![پیش‌نمایش شبیه‌سازی](video/ALA_preview.gif)

پیش‌نمایش بالا یک GIF است. نسخه‌ی کامل بدون صدا: [`video/ALA_video.mp4`](video/ALA_video.mp4) (روی GitHub با کلیک روی فایل پخش می‌شود).

## اسلایدها مرحله‌به‌مرحله

هر اسلاید یک صفحه است با تصویر، فرمول و متن سخنرانی. شروع از [اسلاید ۱](slides/01-title.md) یا [فهرست کامل](slides/README.md). خودِ اسلایدها عمداً بدون فرمول‌اند؛ فرمول‌ها فقط در صفحه‌های همین مخزن آمده‌اند.

| بخش | اسلایدها |
|---|---|
| مقدمه: تکامل، بهینه‌سازی، لمینگ | [۲ تکامل](slides/02-evolution.md) · [۳ بهینه‌سازی](slides/03-optimization.md) · [۴ اکتشاف/بهره‌برداری](slides/04-explore-exploit.md) · [۵ لمینگ‌ها](slides/05-lemmings.md) |
| الگوریتم | [۶ چهار رفتار](slides/06-four-behaviours.md) · [۷ مهاجرت](slides/07-migration.md) · [۸ حفر لانه](slides/08-digging.md) · [۹ غذایابی](slides/09-foraging.md) · [۱۰ فرار](slides/10-evading.md) · [۱۱ انرژی](slides/11-energy.md) · [۱۲ شبه‌کد](slides/12-pseudocode.md) |
| نتایج و جمع‌بندی | [۱۳ نتایج](slides/13-results.md) · [۱۴ مهندسی](slides/14-engineering.md) · [۱۵ نقد](slides/15-limits.md) · [۱۶ پیام‌ها](slides/16-closing.md) · [۱۷ منابع](slides/17-references.md) |

فایل PowerPoint: [`slides/ALA_presentation_light.pptx`](slides/ALA_presentation_light.pptx)

## مطالب تکمیلی

آنچه در اسلایدها جا نشد، به زبان ساده و با عددهای مقاله:

| صفحه | محتوا |
|---|---|
| [نقشه‌ی پوشش مقاله](PAPER_COVERAGE.md) | هر بخش مقاله کجای ارائه آمده است |
| [پیوست ۱: پیش‌زمینه](appendix/01-background.md) | پنج خانواده‌ی فراابتکاری‌ها، چالش‌ها، سهم مقاله |
| [پیوست ۲: آزمایش‌ها](appendix/02-experiments.md) | رقبا، معیارها، حساسیت، همگرایی، پایداری، مقیاس‌پذیری |
| [پیوست ۳: کاربردها](appendix/03-applications.md) | ده مسئله‌ی مهندسی، سلول خورشیدی، FOPID |
| [پیوست ۴: محدودیت‌ها و آینده](appendix/04-limits-future.md) | نقد نویسندگان و کارهای آینده |
| [پیوست ۵: پرسش و پاسخ](appendix/05-faq.md) | پرسش‌های محتمل بعد از ارائه |

## فرمول‌ها در یک نگاه

نمادها: $Z_i$ موقعیت لمینگ $i$، $Z_{best}$ بهترین جواب تا اینجا، $Z_a,Z_b$ همسایه‌های تصادفی، $F=\pm1$ جهت، $t$ تکرار فعلی، $T_{max}$ کل تکرارها.

**انرژی** (تعیین می‌کند بگردیم یا دقیق شویم):

$$E(t)=4\cdot\arctan\!\left(1-\frac{t}{T_{max}}\right)\cdot\ln\!\left(\frac{1}{\mathrm{rand}}\right)$$

اگر $E>1$ اکتشاف، وگرنه بهره‌برداری.

**مهاجرت دوربرد** (اکتشاف، ۳۰٪):

$$Z_i(t+1)=Z_{best}+F\cdot BM\cdot\Big[R\,(Z_{best}-Z_i)+(1-R)\,(Z_i-Z_a)\Big]$$

**حفر لانه** (اکتشاف، ۷۰٪):

$$Z_i(t+1)=Z_i+F\cdot L\cdot(Z_{best}-Z_b),\qquad L=\mathrm{rand}\cdot\left(1+\sin\frac{t}{2}\right)$$

**غذایابی** (بهره‌برداری):

$$Z_i(t+1)=Z_{best}+F\cdot spiral\cdot\mathrm{rand}\cdot Z_i,\qquad spiral=r\,(\sin2\pi r_1+\cos2\pi r_2),\quad r=\lVert Z_{best}-Z_i\rVert$$

**فرار از شکارچی** (بهره‌برداری):

$$Z_i(t+1)=Z_{best}+F\cdot G\cdot\mathrm{Levy}\cdot(Z_{best}-Z_i),\qquad G=2\left(1-\frac{t}{T_{max}}\right)$$

## شبیه‌سازی تعاملی

فایل [`index.html`](index.html) همان شبیه‌سازی را زنده اجرا می‌کند. اگر Pages را روشن کنید (`Settings → Pages → main / root`) از آدرس `https://<نام‌کاربری>.github.io/<نام‌مخزن>/` باز می‌شود؛ یا فایل را دانلود و در مرورگر باز کنید.

## ساختار مخزن

| مسیر | توضیح |
|---|---|
| `slides/` | اسلایدها به‌صورت صفحه‌های Markdown، تصویرها و فایل pptx |
| `appendix/`, `PAPER_COVERAGE.md` | مطالب تکمیلی مقاله و نقشه‌ی پوشش |
| `video/` | ویدیو و GIF پیش‌نمایش |
| `index.html` | شبیه‌سازی تعاملی |
| `src/`, `assets/` | کد ساخت شکل‌ها، ویدیو و ارائه |

## بازسازی

```bash
cd src
pip install numpy matplotlib pillow
python figs.py                       # شکل‌ها در ../assets
mkdir -p vid && python video.py      # ویدیو (نیاز به ffmpeg)
# ارائه: Node.js با pptxgenjs, react, react-dom, react-icons, sharp
cat build2_head.js build2_icons.js build2_a.js build2_b.js > build2.js && node build2.js
```

مسیرها نسبی‌اند. `build2.js` ماژول `apply_theme.js` را از محیط ساخت لازم دارد؛ اگر ندارید، خط `applyTheme` را حذف کنید.

## نکته‌ی تصویرها

تصویرهای `slides/img` از روی فایل pptx با فونت جایگزین (Vazirmatn) ساخته شده‌اند، چون فونت B Nazanin در محیط ساخت نبود؛ ظاهر دقیق در PowerPoint کمی فرق دارد. برای تصویر دقیق: File ← Export ← JPEG و جایگزین کردن فایل‌های `s-01.jpg` تا `s-17.jpg`.

## نکته‌ی علمی

شبیه‌سازی یک پیاده‌سازی آموزشی ساده است و کد رسمی مقاله نیست. پذیرفتن حرکت فقط در صورت بهتر شدن و سهم ۵۰/۵۰ غذایابی و فرار فرض من است و در متن مقاله صریح نیامده. کد رسمی: <https://github.com/StevenShaw98/Artificial-Lemming-Algorithm>

## مجوز

کد MIT، متن و شکل‌ها CC BY 4.0. محتوای علمی متعلق به نویسندگان مقاله است؛ لطفاً ارجاع دهید.

</div>
