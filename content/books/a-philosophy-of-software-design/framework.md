---
book: a-philosophy-of-software-design
title: "چارچوب کتاب: از پیچیدگی تا ماژول عمیق و کد واضح"
lang: fa
post_map: "نقشه‌ی فصل‌ها"
---

# چارچوب کتاب: از پیچیدگی تا ماژول عمیق و کد واضح

[کتاب](README.md) · [فصل ۱ ←](chapters/01-introduction.md)

این صفحه **سنتز خود vault** است، نه بخشی از کتاب. اوسترهوت کتابش را بدون بخش‌بندی رسمی نوشته و فصل‌ها یکی‌یکی ابزاری می‌دهند: ماژول عمیق، پنهان‌سازی اطلاعات، comment، نام. این‌جا رشته‌ی مشترکشان پیدا می‌شود: یک دشمن، یعنی پیچیدگی، و چند اصل که هر کدام راهی برای کم کردن وابستگی یا ابهام‌اند.

چارچوب سه لایه دارد. **نقشه‌ی کتاب** فصل‌ها را در شش گروه می‌گذارد؛ این گروه‌بندی مال vault است و کتاب خودش بخش ندارد. **شش اصل** بر پایه‌ی اصل‌ها و red flagهای فهرست خود کتاب ([۲۲](chapters/22-conclusion.md)) ساخته شده‌اند. **راهنمای تصمیم و stack** می‌گوید برای هر موقعیت کدام فصل را باز کنید و هر اصل در کدی که تیم داده می‌نویسد کجا می‌نشیند. نام اصل‌ها و red flagها مال نویسنده است؛ دسته‌بندی‌شان مال vault.

## تصویر کل

### کل کتاب در سه جمله

خوانش vault از کتاب، پیش از هر جزئی:

1. **پیچیدگی هر چیزی است که فهمیدن و تغییر دادن سیستم را سخت می‌کند، و دو علت دارد: وابستگی و ابهام.** سه نشانه‌اش change amplification و cognitive load و unknown unknowns است ([۲](chapters/02-the-nature-of-complexity.md)).
2. **با برنامه‌نویسی استراتژیک و ماژول‌های عمیق با آن می‌جنگید.** هر روز سرمایه‌گذاری کوچک در طراحی می‌کنید و جزئیات را پشت interfaceهای ساده پنهان می‌کنید ([۳](chapters/03-working-code-isnt-enough.md)، [۴](chapters/04-modules-should-be-deep.md)، [۵](chapters/05-information-hiding-and-leakage.md)).
3. **نمایان کردن abstraction با comment و نام و یکدستی.** abstraction را برای خواننده قابل دیدن کنید. کد خوب کدی است که خواننده‌اش حدس اولش را درست می‌زند ([۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)، [۱۷](chapters/17-consistency.md)، [۱۸](chapters/18-code-should-be-obvious.md)).

### از کل به جزء

```mermaid
flowchart TD
    Z1["سطح ۱، کل: پیچیدگی و شش گروه فصل"] --> Z2["سطح ۲، نگاه: شش اصل با دام و ابزار"]
    Z2 --> Z3["سطح ۳، تصمیم: از موقعیت به فصل و دام‌ها"]
    Z3 --> Z4["سطح ۴، کار: اصل‌ها در کد تیم داده"]
    Z4 --> Z5["سطح ۵، جزء: هر ۲۲ فصل و نقشش"]
```

## نقشه‌ی کتاب

### از مسئله تا کاربرد

*سطح ۱ از ۵: کل.*

کتاب از تعریف مسئله شروع می‌کند، ابزارهای طراحی ماژول را می‌دهد، بعد به مستندسازی و خوانایی می‌رسد و آخر اصل‌ها را روی روندها و performance محک می‌زند. شش گروه زیر مال vault است.

```mermaid
flowchart TD
    A["گروه مسئله: پیچیدگی و برنامه‌نویسی استراتژیک ۱–۳"] --> B["گروه ماژول: عمق و پنهان‌سازی و لایه‌ها ۴–۱۰"]
    B --> C["گروه روش: دو بار طراحی کنید ۱۱"]
    C --> D["گروه مستند: comment و نام و تغییر کد ۱۲–۱۶"]
    D --> E["گروه خوانا: یکدستی و کد واضح ۱۷–۱۸"]
    E --> F["گروه کاربرد: روندها و performance و آنچه مهم است ۱۹–۲۲"]
```

### گروه‌ها و پرسش‌هایشان

| گروه | پرسش اصلی | فصل‌ها |
|---|---|---|
| مسئله | پیچیدگی چیست و چرا انباشته می‌شود؟ | [۱](chapters/01-introduction.md)، [۲](chapters/02-the-nature-of-complexity.md)، [۳](chapters/03-working-code-isnt-enough.md) |
| ماژول | ماژول‌ها را چطور بشکنیم که interfaceشان ساده و پیاده‌سازی‌شان پنهان بماند؟ | [۴](chapters/04-modules-should-be-deep.md)، [۵](chapters/05-information-hiding-and-leakage.md)، [۶](chapters/06-general-purpose-modules-are-deeper.md)، [۷](chapters/07-different-layer-different-abstraction.md)، [۸](chapters/08-pull-complexity-downwards.md)، [۹](chapters/09-better-together-or-better-apart.md)، [۱۰](chapters/10-define-errors-out-of-existence.md) |
| روش | کدام طرح را انتخاب کنیم؟ | [۱۱](chapters/11-design-it-twice.md) |
| مستند | abstraction را چطور ثبت و در تغییر حفظ کنیم؟ | [۱۲](chapters/12-why-write-comments-the-four-excuses.md)، [۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)، [۱۴](chapters/14-choosing-names.md)، [۱۵](chapters/15-write-the-comments-first.md)، [۱۶](chapters/16-modifying-existing-code.md) |
| خوانا | چطور کد برای خواننده بدیهی شود؟ | [۱۷](chapters/17-consistency.md)، [۱۸](chapters/18-code-should-be-obvious.md) |
| کاربرد | اصل‌ها در برابر روندها، سرعت و تصمیم‌های مهم چطور دوام می‌آورند؟ | [۱۹](chapters/19-software-trends.md)، [۲۰](chapters/20-designing-for-performance.md)، [۲۱](chapters/21-decide-what-matters.md)، [۲۲](chapters/22-conclusion.md) |

## شش اصل

*سطح ۲ از ۵: نگاه.*

هر اصل با یک زنجیره‌ی چهارتایی شروع می‌شود: **دام** رایج، **اصل**، **ابزاری** که اصل را عملی می‌کند و **نتیجه**. بعد سه نکته می‌آید که هر کدام به فصل‌هایش پیوند دارد. نام اصل‌ها و red flagها از فهرست‌های پایان کتاب است ([۲۲](chapters/22-conclusion.md))؛ ترتیب و دسته‌بندی‌شان مال vault.

```mermaid
flowchart TD
    T["دام: عادتی که پیچیدگی می‌سازد"] --> M["اصل: ایده‌ای که کتاب پیشنهاد می‌کند"]
    M --> X["ابزار: فصل‌ها و red flagهای کتاب"]
    X --> R["نتیجه: سیستمی که فهمیدن و تغییرش آسان است"]
```

### اصل ۱: پیچیدگی تدریجی است؛ سرمایه‌گذاری کوچک مداوم کنید

```mermaid
flowchart TD
    A1["دام: برنامه‌نویسی تاکتیکی و میان‌بر"] --> B1["اصل: به چیزهای کوچک حساس باشید"]
    B1 --> C1["ابزار: سرمایه‌گذاری ۱۰ تا ۲۰ درصد، دو بار طراحی"]
    C1 --> D1["نتیجه: طراحی که با هر تغییر بهتر می‌شود"]
```

- **هیچ وابستگی یا ابهامی تنها مشکل‌ساز نیست؛ انباشتشان است.** پس باید به چیزهای کوچک حساس بود ([۲](chapters/02-the-nature-of-complexity.md)).
- **کدی که کار می‌کند کافی نیست.** برنامه‌نویسی استراتژیک مداوم و کوچک سرمایه‌گذاری می‌کند و tactical tornado پشت سرش ویرانی می‌گذارد ([۳](chapters/03-working-code-isnt-enough.md)).
- **اولین طرح بعید است بهترین باشد، و هر تغییر کد فرصتی برای بهتر کردن ساختار است.** طرح‌ها را دو بار بکشید و هر تغییر را طوری بدهید که انگار سیستم از اول برای آن طراحی شده ([۱۱](chapters/11-design-it-twice.md)، [۱۶](chapters/16-modifying-existing-code.md)).

### اصل ۲: ماژول‌ها باید عمیق باشند

```mermaid
flowchart TD
    A2["دام: classitis و ماژول سطحی"] --> B2["اصل: ماژول‌ها باید عمیق باشند"]
    B2 --> C2["ابزار: interface رایج‌ترین استفاده، آزمون pass-through"]
    C2 --> D2["نتیجه: کارکرد زیاد پشت interface کوچک"]
```

- **عمق یعنی منفعت در برابر هزینه.** ماژول سطحی red flag است و classitis سیستم را پیچیده می‌کند ([۴](chapters/04-modules-should-be-deep.md)).
- **هر لایه abstraction خودش را می‌خواهد.** Pass-Through Method و decorator معمولاً ماژول سطحی می‌سازند و getter و setter هم همین‌طورند ([۷](chapters/07-different-layer-different-abstraction.md)، [۱۹](chapters/19-software-trends.md)).
- **ساده‌تر معمولاً سریع‌تر است.** performance را حول مسیر بحرانی طراحی کنید و پیش از تغییر اندازه بگیرید ([۲۰](chapters/20-designing-for-performance.md)).

### اصل ۳: اطلاعات را پنهان کنید و ماژول‌ها را general-purpose بسازید

```mermaid
flowchart TD
    A3["دام: نشت اطلاعات و temporal decomposition"] --> B3["اصل: هر دانش در یک ماژول"]
    B3 --> C3["ابزار: ماژول somewhat general-purpose، جدا کردن مهم"]
    C3 --> D3["نتیجه: تغییر محلی و interface ساده"]
```

- **نشت اطلاعات یعنی یک تصمیم طراحی در چند ماژول.** ماژول‌ها را بر پایه‌ی دانش بشکنید و نه ترتیب اجرا ([۵](chapters/05-information-hiding-and-leakage.md)).
- **ماژول general-purpose عمیق‌تر است.** کد special-purpose را به بالا یا پایین ببرید و حالت عادی را طوری بسازید که special case لازم نشود ([۶](chapters/06-general-purpose-modules-are-deeper.md)).
- **مهم را از نامهم جدا کنید.** interface فقط چیزی را نشان دهد که برای کاربر مهم است و تا جای ممکن کم‌چیز مهم باشد ([۲۱](chapters/21-decide-what-matters.md)).

### اصل ۴: پیچیدگی را به پایین بکشید و خطا را از میان بردارید

```mermaid
flowchart TD
    A4["دام: exception و پارامتر config برای فرار از مسئله"] --> B4["اصل: interface ساده مهم‌تر از پیاده‌سازی ساده"]
    B4 --> C4["ابزار: کشیدن پیچیدگی، یکی یا جدا کردن، تعریف خطا"]
    C4 --> D4["نتیجه: caller ساده و مسیر خطای کوتاه"]
```

- **ساده بودن interface مهم‌تر از ساده بودن پیاده‌سازی است.** پیچیدگی را به پایین بکشید، ولی افراط نکنید ([۸](chapters/08-pull-complexity-downwards.md)).
- **شکستن بی‌هزینه نیست.** کد را یکی کنید اگر اطلاعات مشترک دارد یا interface را ساده می‌کند، و general-purpose را از special-purpose جدا کنید ([۹](chapters/09-better-together-or-better-apart.md)).
- **مفهوم exception بخشی از interface است.** اول تعریف را طوری بنویسید که خطا وجود نداشته باشد؛ بعد mask و aggregation و در آخر crash ([۱۰](chapters/10-define-errors-out-of-existence.md)).

### اصل ۵: abstraction را با comment و نام ثبت کنید

```mermaid
flowchart TD
    A5["دام: comment نوشتن بعد از کد یا اصلاً ننوشتن"] --> B5["اصل: بدون comment abstraction وجود ندارد"]
    B5 --> C5["ابزار: interface comment، نام دقیق، comment اول"]
    C5 --> D5["نتیجه: کاربر بی‌خواندن پیاده‌سازی از ماژول استفاده می‌کند"]
```

- **هر comment باید چیزی را بگوید که از کد پیدا نیست.** دقت را commentهای سطح پایین می‌دهند و شهود را commentهای سطح بالا ([۱۲](chapters/12-why-write-comments-the-four-excuses.md)، [۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)).
- **نام باید دقیق باشد و انتخاب‌کردنش نشانه‌ی طراحی است.** Hard to Pick Name یعنی خود موجودیت تعریف روشنی ندارد ([۱۴](chapters/14-choosing-names.md)).
- **نوشتن comment پیش از کد لازم است.** comment بلند علامت abstraction ضعیف است و تصمیم‌ها را کنار کد نگه دارید، نه در commit log ([۱۵](chapters/15-write-the-comments-first.md)، [۱۶](chapters/16-modifying-existing-code.md)).

### اصل ۶: نرم‌افزار را برای آسانی خواندن طراحی کنید

```mermaid
flowchart TD
    A6["دام: کد بی‌قاعده و حدس‌ناپذیر"] --> B6["اصل: خواننده بدیهی بودن را تعیین می‌کند"]
    B6 --> C6["ابزار: یکدستی، نام، فاصله‌گذاری، comment"]
    C6 --> D6["نتیجه: حدس اول خواننده درست است"]
```

- **یکدستی اهرم شناختی است.** چیزهای مشابه را مشابه و چیزهای متفاوت را متفاوت انجام دهید، و در فایل تازه «When in Rome» ([۱۷](chapters/17-consistency.md)).
- **واضح بودن را خواننده تعیین می‌کند.** اگر reviewer می‌گوید واضح نیست، واضح نیست ([۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)، [۱۸](chapters/18-code-should-be-obvious.md)).
- **کد را برای راحتی خواندن بنویسید.** رویدادمحور بودن و containerهای عمومی مثل `Pair` وضوح را کم می‌کنند و Nonobvious Code علامتش است ([۱۸](chapters/18-code-should-be-obvious.md)).

## از موقعیت به فصل

*سطح ۳ از ۵: تصمیم.*

| موقعیت | اول بخوانید | بعد |
|---|---|---|
| deadline نزدیک است و میان‌بر وسوسه می‌کند | [۳](chapters/03-working-code-isnt-enough.md#۳۱-برنامهنویسی-تاکتیکی) | [۱۶](chapters/16-modifying-existing-code.md#۱۶۱-استراتژیک-بمانید) |
| تغییر یک ستون یا schema ده فایل را عوض می‌کند | [۲](chapters/02-the-nature-of-complexity.md#۲۲-نشانههای-پیچیدگی) | [۵](chapters/05-information-hiding-and-leakage.md#۵۲-نشت-اطلاعات) |
| تابعی فقط آرگومان‌هایش را به تابع دیگر می‌دهد | [۷](chapters/07-different-layer-different-abstraction.md#۷۱-pass-through-methodها) | [۴](chapters/04-modules-should-be-deep.md#۴۵-ماژولهای-سطحی) |
| تابع بلند است و می‌خواهید تکه‌اش کنید | [۹](chapters/09-better-together-or-better-apart.md#۹۷-شکستن-و-یکی-کردن-متدها) | [۴](chapters/04-modules-should-be-deep.md#۴۶-classitis) |
| try/except و exception در هر لایه پخش شده | [۱۰](chapters/10-define-errors-out-of-existence.md#۱۰۱-چرا-exceptionها-پیچیدگی-میآورند) | [۸](chapters/08-pull-complexity-downwards.md) |
| طراحی یک ماژول یا API جدید | [۱۱](chapters/11-design-it-twice.md) | [۶](chapters/06-general-purpose-modules-are-deeper.md#۶۵-پرسشهایی-که-از-خودتان-بپرسید) |
| نام متغیر یا جدول مبهم است | [۱۴](chapters/14-choosing-names.md#۱۴۳-نامها-باید-دقیق-باشند) | [۱۵](chapters/15-write-the-comments-first.md#۱۵۳-comment-ابزار-طراحی-است) |
| reviewer می‌گوید کد واضح نیست | [۱۸](chapters/18-code-should-be-obvious.md#۱۸۲-چه-چیزهایی-کد-را-کموضوحتر-میکنند) | [۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md) |
| هر نفر به سبک خودش می‌نویسد | [۱۷](chapters/17-consistency.md#۱۷۲-تضمین-یکدستی) | [۱۸](chapters/18-code-should-be-obvious.md) |
| کند بودن را حدس می‌زنید | [۲۰](chapters/20-designing-for-performance.md#۲۰۲-پیش-از-تغییر-و-پس-از-آن-اندازه-بگیرید) | [۴](chapters/04-modules-should-be-deep.md) |
| بحث بر سر TDD و design pattern | [۱۹](chapters/19-software-trends.md#۱۹۴-توسعهی-test-driven) | [۳](chapters/03-working-code-isnt-enough.md) |
| معلوم نیست چه چیزی مهم است | [۲۱](chapters/21-decide-what-matters.md#۲۱۱-چطور-تصمیم-بگیریم-چه-چیزی-مهم-است) | [۱۱](chapters/11-design-it-twice.md) |

## دام‌ها

1. **ساختن میان‌بر تاکتیکی** که هر کدام منطقی به نظر می‌رسد و انباشته‌شان پیچیدگی می‌شود ([۳](chapters/03-working-code-isnt-enough.md)).
2. **ماژول سطحی و classitis**، یعنی کلاس بیشتر را بهتر دانستن ([۴](chapters/04-modules-should-be-deep.md)).
3. **نشت اطلاعات و temporal decomposition**، یعنی شکستن کد بر پایه‌ی ترتیب اجرا ([۵](chapters/05-information-hiding-and-leakage.md)).
4. **ویژه‌سازی بیش از حد** به‌جای ماژول general-purpose ([۶](chapters/06-general-purpose-modules-are-deeper.md)).
5. **متدهای Pass-Through و decorator سطحی** که فقط لایه اضافه می‌کنند ([۷](chapters/07-different-layer-different-abstraction.md)).
6. **بالا فرستادن پیچیدگی** با exception و پارامتر config ([۸](chapters/08-pull-complexity-downwards.md)).
7. **شکستن متد فقط به خاطر طول** و Conjoined Methods ([۹](chapters/09-better-together-or-better-apart.md)).
8. **پراکندن exception** به‌جای تعریف خطا از میان رفتنی ([۱۰](chapters/10-define-errors-out-of-existence.md)).
9. **باور به طرح اول** و نساختن گزینه‌ی دوم ([۱۱](chapters/11-design-it-twice.md)).
10. **چهار بهانه‌ی ننوشتن comment** و Comment Repeats Code ([۱۲](chapters/12-why-write-comments-the-four-excuses.md)، [۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)).
11. **نام‌های Vague Name و Hard to Pick Name** ([۱۴](chapters/14-choosing-names.md)).
12. **دیر نوشتن comment**، یا ماندن در دام «کوچک‌ترین تغییر ممکن» ([۱۵](chapters/15-write-the-comments-first.md)، [۱۶](chapters/16-modifying-existing-code.md)).
13. **کد Nonobvious Code**، یعنی چیزی که فقط به نویسنده‌اش واضح است ([۱۸](chapters/18-code-should-be-obvious.md)).
14. **روش TDD بیش از حد تدریجی** و feature به‌جای abstraction به‌عنوان گام توسعه ([۱۹](chapters/19-software-trends.md)).
15. **بهینه‌سازی با شهود** به‌جای اندازه‌گیری ([۲۰](chapters/20-designing-for-performance.md)).

## در stack شما

*سطح ۴ از ۵: کار.*

اصل‌ها روی کدی که تیم داده می‌نویسد هم جواب می‌دهند. [stack مرجع](../../../practice/reference-stack.md) را بخوانید؛ این‌جا فقط کد و config آن مهم است.

| بخش stack | اصل | فصل‌ها | یادآوری |
|---|---|---|---|
| کد loader و DAG در Python | ۲، ۳ | [۴](chapters/04-modules-should-be-deep.md#۴۳-abstractionها)، [۵](chapters/05-information-hiding-and-leakage.md#۵۱-پنهانسازی-اطلاعات)، [۶](chapters/06-general-purpose-modules-are-deeper.md#۶۱-کلاسها-را-تا-اندازهای-general-purpose-کنید) | تصمیم قالب و schedule و cursor یک جا بماند و DAG فقط interface ساده‌ی loader را ببیند |
| فایل YAML هر جدول | ۴ | [۸](chapters/08-pull-complexity-downwards.md#۸۲-مثال-پارامترهای-config) | پارامتر config اغلب بهانه‌ی فرار است؛ پیش‌فرض خوب بگذارید |
| مدل‌های SQL در Silver و Gold | ۵، ۶ | [۱۴](chapters/14-choosing-names.md#۱۴۳-نامها-باید-دقیق-باشند)، [۱۵](chapters/15-write-the-comments-first.md#۱۵۳-comment-ابزار-طراحی-است)، [۱۸](chapters/18-code-should-be-obvious.md#۱۸۲-چه-چیزهایی-کد-را-کموضوحتر-میکنند) | نام دقیق و comment برای منطق پنهان؛ سه subquery و `flag2` علامت Nonobvious Code است |
| تست در GitLab CI | ۱، ۲ | [۱۹](chapters/19-software-trends.md#۱۹۳-unit-test)، [۱۶](chapters/16-modifying-existing-code.md#۱۶۱-استراتژیک-بمانید) | مجموعه‌ی تست به refactor جرأت می‌دهد؛ با هر تغییر ساختار را بهتر کنید |
| config در Git و Argo CD | ۱، ۶ | [۱۶](chapters/16-modifying-existing-code.md#۱۶۲-نگهداری-commentها-commentها-را-نزدیک-کد-نگه-دارید)، [۱۷](chapters/17-consistency.md#۱۷۲-تضمین-یکدستی) | توضیح تصمیم کنار کد و config باشد و قالب هر config یکدست |
| بررسی خطا بین لایه‌ها | ۴ | [۱۰](chapters/10-define-errors-out-of-existence.md#۱۰۳-خطاها-را-با-تعریف-از-میان-بردارید) | تعریف را طوری بنویسید که حالت خالی خطا نباشد؛ فقط خطای مهم دیده شود |
| prediction API | ۲، ۳ | [۴](chapters/04-modules-should-be-deep.md#۴۲-interface-شامل-چه-چیزهایی-است)، [۶](chapters/06-general-purpose-modules-are-deeper.md#۶۱-کلاسها-را-تا-اندازهای-general-purpose-کنید)، [۲۰](chapters/20-designing-for-performance.md#۲۰۳-حول-مسیر-بحرانی-طراحی-کنید) | رایج‌ترین استفاده را ساده کنید، interface را general-purpose نگه دارید و مسیر بحرانی را اندازه بگیرید |
| code review مرج‌ریکوئست‌ها | ۵، ۶ | [۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)، [۲۲](chapters/22-conclusion.md#خلاصهی-red-flagها) | فهرست red flagهای کتاب چک‌لیست review باشد |

> **In practice:** یک MR جدول تازه‌ای به loader اضافه می‌کند. تابعی `load_table` دارد که فقط آرگومان‌هایش را به تابع دیگری می‌دهد، و سه پارامتر config تازه آورده که هیچ‌کس نمی‌داند چه مقداری بدهد.
>
> **Your turn:** با این چارچوب، reviewer چه می‌گوید؟
>
> *Answer:* آن تابع یک Pass-Through Method است و بهتر است حذف یا merge شود ([۷](chapters/07-different-layer-different-abstraction.md#۷۱-pass-through-methodها)). هر پارامتر config پیچیدگی را بالا می‌فرستد؛ بپرسید آیا loader خودش مقدار بهتری حساب می‌کند و برای هر پارامتر پیش‌فرض معقول بگذارید ([۸](chapters/08-pull-complexity-downwards.md#۸۲-مثال-پارامترهای-config)). نام‌ها و commentهای interface هم باید بگویند هر پارامتر چه می‌کند ([۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md#۱۳۵-مستندسازی-interface)، [۱۴](chapters/14-choosing-names.md#۱۴۳-نامها-باید-دقیق-باشند)).

## نقشه‌ی فصل‌ها

*سطح ۵ از ۵: جزء.*

| فصل | گروه | اصل | نقش در چارچوب |
|---|---|---|---|
| [۱](chapters/01-introduction.md) | مسئله | همه | هدف کتاب، دو راه مبارزه با پیچیدگی، red flag |
| [۲](chapters/02-the-nature-of-complexity.md) | مسئله | ۱ | تعریف پیچیدگی، سه نشانه، وابستگی و ابهام |
| [۳](chapters/03-working-code-isnt-enough.md) | مسئله | ۱ | برنامه‌نویسی استراتژیک در برابر تاکتیکی |
| [۴](chapters/04-modules-should-be-deep.md) | ماژول | ۲ | ماژول عمیق، ماژول سطحی، classitis |
| [۵](chapters/05-information-hiding-and-leakage.md) | ماژول | ۳ | پنهان‌سازی اطلاعات، نشت، temporal decomposition |
| [۶](chapters/06-general-purpose-modules-are-deeper.md) | ماژول | ۳ | ماژول general-purpose و special case |
| [۷](chapters/07-different-layer-different-abstraction.md) | ماژول | ۲ | هر لایه abstraction خودش، pass-through، decorator |
| [۸](chapters/08-pull-complexity-downwards.md) | ماژول | ۴ | کشیدن پیچیدگی به پایین |
| [۹](chapters/09-better-together-or-better-apart.md) | ماژول | ۴ | یکی کردن یا جدا کردن، شکستن متد |
| [۱۰](chapters/10-define-errors-out-of-existence.md) | ماژول | ۴ | تعریف خطا از میان رفتنی، mask، aggregation |
| [۱۱](chapters/11-design-it-twice.md) | روش | ۱ | دو بار طراحی کردن |
| [۱۲](chapters/12-why-write-comments-the-four-excuses.md) | مستند | ۵ | چهار بهانه‌ی ننوشتن comment |
| [۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md) | مستند | ۵ | comment سطح پایین و بالا، interface و implementation |
| [۱۴](chapters/14-choosing-names.md) | مستند | ۵ | انتخاب نام دقیق |
| [۱۵](chapters/15-write-the-comments-first.md) | مستند | ۵ | نوشتن comment پیش از کد |
| [۱۶](chapters/16-modifying-existing-code.md) | مستند | ۱ | تغییر کد موجود و نگه‌داشتن طرح |
| [۱۷](chapters/17-consistency.md) | خوانا | ۶ | یکدستی در نام و سبک و interface |
| [۱۸](chapters/18-code-should-be-obvious.md) | خوانا | ۶ | کد واضح و Nonobvious Code |
| [۱۹](chapters/19-software-trends.md) | کاربرد | ۲ | inheritance، agile، TDD، pattern، getter و setter |
| [۲۰](chapters/20-designing-for-performance.md) | کاربرد | ۲ | سادگی و performance، مسیر بحرانی |
| [۲۱](chapters/21-decide-what-matters.md) | کاربرد | ۳ | جدا کردن مهم از نامهم |
| [۲۲](chapters/22-conclusion.md) | کاربرد | همه | جمع‌بندی، فهرست اصل‌ها و red flagها |
