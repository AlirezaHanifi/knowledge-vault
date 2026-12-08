# سقف بهینه‌سازی و انتخاب قدم بعدی

این آزمایش یک منحنی نمایی را به دو نقطه‌ی آغاز و پایان مثال کتاب و سقف تخمینی ۹٪ وصل می‌کند. سپس بهبودهای هفت‌روزه را مقایسه می‌کند و برای هدف ۷٪ و ۱۰٪ مشخص می‌نماید که ادامه‌ی optimization، رفتن به bottleneck بعدی یا تغییر strategy کدام تصمیم منطقی است.

*تصویری از Lean Analytics، بخش ساختن baseline و local maximum، صص. ۳۴۷–۳۴۹. شکل منحنی و سقف ۱۴٪ برای strategy تازه ساخت vault‌اند و پیاده‌سازی مال خود vault است. خروجی ترمینال انگلیسی می‌ماند.*

## اجرا

```sh
python3 script.py
```

## خروجی مورد انتظار

```text
Book anchors and vault curve (pp. 347-349)
  day 1: 0.30% (book: about 0.3%)
  day 30: 8.20% (book: 8.2% from 1,462 visitors)
  estimated current-strategy cap: 9.0%
  intermediate points are a vault model, not the book's raw observations

Diminishing seven-day gains
  days  1- 7: +3.388 percentage points
  days  8-14: +1.905 percentage points
  days 15-21: +1.071 percentage points
  days 22-28: +0.603 percentage points

Decision at day 30
  target 7.0%: move to the next bottleneck; the target is already met
  target 10.0%: change strategy; target exceeds the 9.0% cap

Hypothetical new strategy (vault scenario, not a forecast)
  assumed cap: 14.0%
  model crossing day for 10.0%: 16
  model day 30 conversion: 12.74%
  required action: run fresh experiments and inspect the new acquisition cohort
```

## به چه چیزی نگاه کنید

- منحنی در روز اول ۰٫۳۰٪ و در روز سی ۸٫۲۰٪ می‌شود؛ نقاط میانی برازش vault‌اند، نه داده‌ی روزانه‌ی منتشرشده در کتاب.
- بهبود هفت‌روزه از ۳٫۳۸۸ نقطه‌ی درصدی به ۰٫۶۰۳ نقطه می‌رسد؛ همین کاهش، diminishing returns را عددی می‌کند.
- هدف ۷٪ پیش از پایان ماه پاس می‌شود، بنابراین ادامه تا سقف ۹٪ لازم نیست و رفتن به bottleneck بعدی ممکن است ارزشمندتر باشد.
- هدف ۱۰٪ بالاتر از سقف strategy فعلی است؛ تکرار بهبودهای کوچک همان مسیر به آن نمی‌رسد.
- سقف ۱۴٪ و عبور از ۱۰٪ در روز شانزده فقط سناریوی فرضی است. strategy تازه باید experiment و cohort تازه بسازد، نه اینکه منحنی قدیمی را تضمین کند.

## پیوندها

- [فصل ۲۸: وقتی baseline ندارید](../../chapters/28-what-to-do-when-you-dont-have-a-baseline.md)
- [شبیه‌سازی local maximum](../../widgets/28-diminishing-returns.html)
