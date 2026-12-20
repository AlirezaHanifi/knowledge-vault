# پارامترهای HTTP: interface سطحی در برابر interface عمیق

وقتی قاعده‌ی encoding یا نمایش داخلی پارامترهای یک درخواست HTTP عوض شود، چند جای برنامه باید دست بخورد؟ دوازده handler هر کدام چند پارامتر می‌خوانند و هر کدام دو بار نوشته شده‌اند. در طراحی A، کلاس request فقط map خام را می‌دهد و هر handler خودش محل پارامتر را می‌داند، کدگشایی و تبدیل به عدد را هم خودش می‌کند. در طراحی B، کلاس request دو method دارد، `get_parameter(name)` و `get_int_parameter(name)`، و محل پارامتر و encoding و تبدیل نوع را پنهان می‌کند. اسکریپت سه تغییر را یکی‌یکی روی هر دو طراحی اعمال می‌کند و می‌شمارد کدام handlerها مقدار غلط می‌گیرند یا خطا می‌دهند.

*این آزمایش مثال «مدیریت پارامترهای HTTP» از کتاب A Philosophy of Software Design را نشان می‌دهد، یعنی بخش ۵.۶، صص. ۳۴–۳۶: `getParams` که map داخلی را بیرون می‌دهد در برابر `getParameter` و `getIntParameter`. دوازده handler و سه تغییر و شمردن «جاهایی که باید عوض شوند» مال خود vault است، نه نتیجه‌ای از کتاب. شمارنده‌ی ستون «library» با دست شمرده شده است: هر تغییر در طراحی B حداکثر یک تابع داخل کلاس request را عوض می‌کند.*

خروجی انگلیسی می‌ماند، چون بیشتر ترمینال‌ها متن راست‌به‌چپ را بد نشان می‌دهند.

## اجرا

با Python نسخه‌ی ۳٫۱۰ به بالا، فقط کتابخانه‌ی استاندارد، و قطعی بدون تصادف:

```sh
python3 http_params.py
```

## خروجی مورد انتظار

```text
12 handlers; 8 of them decode a string parameter by hand in design A

change                                                   A: sites B: sites B: library
0. baseline (nothing changes)                                   0        0          0
1. a map becomes a list of pairs (repeated names)              12        0          1
2. '+' now means a plus sign; space is %20                      3        0          1
    A fails in: search, tag_photo, rename_album
3. the client moves parameters between line and body           12        0          0

sites = handlers that return a wrong value or crash and so must be edited;
library = functions edited inside design B's request class (counted by hand: _decode, the store).
```

## به چه چیزی نگاه کنید

- تغییر ۱ نمایش داخلی را عوض می‌کند، از map به فهرست جفت‌ها. در طراحی A هر دوازده handler که `params[name]` را مستقیم می‌خوانند می‌شکنند، چون map بخشی از interface بود. کتاب همین را می‌گوید: هر تغییر در نمایش داخلی به interface می‌رسد و همه‌ی فراخواننده‌ها را عوض می‌کند (ص. ۳۵). در طراحی B هیچ handlerی نمی‌شکند.
- تغییر ۲ قاعده‌ی encoding است. فقط handlerهایی می‌شکنند که مقداری با نشانه‌ی `+` را کدگشایی می‌کنند، یعنی سه تا از هشت handlerی که رشته را خودشان کدگشایی می‌کنند. بقیه به‌طور اتفاقی سالم می‌مانند، و این سلامت به داده‌ی آزمایش بسته است نه به طراحی. در B یک تابع، `_decode`، عوض می‌شود.
- تغییر ۳ محل پارامتر را عوض می‌کند، از first line به body. در طراحی A هر handler محل را در کد خودش دارد، پس همه می‌شکنند. در B کلاس request هر دو محل را merge می‌کند و هیچ چیز عوض نمی‌شود. این همان انتخاب خوب دانشجوها در کتاب است که تفاوت first line و body را از فراخواننده پنهان کردند.
- هر handlerی که A را دارد می‌توانست دفاعی‌تر نوشته شود، مثلاً با merge دو map در همان‌جا. آن‌وقت تغییر ۳ را تاب می‌آورد، ولی همان merge در دوازده جا تکرار می‌شود: نشت اطلاعات به شکل دیگر.

## پیوندها

- یادداشت فصل: [فصل ۵: پنهان‌سازی اطلاعات و نشت آن](../../chapters/05-information-hiding-and-leakage.md) — بخش ۵.۶، صص. ۳۴–۳۶
