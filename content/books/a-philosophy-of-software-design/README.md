---
title: "A Philosophy of Software Design"
short_title: "APOSD"
edition: "2nd"
authors: ["John Ousterhout"]
publisher: "Yaknyam Press"
year: 2021
published: "2021-07"
pages: 185
isbn_print: "978-1-7321022-1-7"
toc_source: "Contents and EPUB navigation (Yaknyam Press, Second Edition v2.0, July 2021)"
toc_verified: "2026-12-19"
source_file: "book.epub (kept locally, gitignored; the EPUB carries the print edition's page map, 185 pages; `scripts/pdf.py epub` writes its text with printed page N as page N+1, so printed page = PDF page − 1)"
cover: "cover.jpg"
topic: software
lang: fa
---

# A Philosophy of Software Design, 2nd Edition

**فایل [`index.html`](index.html) را در مرورگر باز کنید** تا نسخه‌ی تعاملی را ببینید: برای هر فصل یک درس اسلاید‌به‌اسلاید، با شبیه‌سازی‌های جاسازی‌شده و خودسنجی. هر چیزی که این‌جاست روی GitHub هم خوب خوانده می‌شود.

## درباره‌ی کتاب

کتاب *A Philosophy of Software Design* درباره‌ی **شکستن مسئله** است: اینکه یک سیستم نرم‌افزاری پیچیده را چطور به ماژول‌هایی مثل کلاس و متد بشکنیم که بشود هر کدام را کم‌وبیش مستقل پیاده کرد. جان اوسترهوت این مسئله را بنیادی‌ترین مسئله‌ی علوم کامپیوتر می‌داند و کتاب را از درس CS 190 دانشگاه Stanford بیرون کشیده، درسی که مثل کلاس نگارش اداره می‌شود: دانشجوها پروژه‌ای بزرگ می‌نویسند، code review پس می‌گیرند و بازنویسی می‌کنند (پیش‌گفتار).

حرف اصلی کتاب این است که **بزرگ‌ترین محدودیت نوشتن نرم‌افزار، توان ما در فهمیدن سیستمی است که می‌سازیم** (p. 1). پیچیدگی با هر feature انباشته می‌شود، و دو راه برای جنگیدن با آن هست: حذفش با ساده‌تر و واضح‌تر کردن کد، و کپسوله کردنش با طراحی ماژولار (pp. 1–2). چون نرم‌افزار انعطاف‌پذیر است، طراحی هیچ‌وقت تمام نمی‌شود؛ پس developer باید همیشه به پیچیدگی فکر کند (p. 3).

کتاب دو هدف دارد: گفتن اینکه پیچیدگی چیست و چطور می‌شود شناختش، و دادن تکنیک‌هایی برای کم کردنش. دستور پخت ساده‌ای در کار نیست؛ آنچه می‌آید مفهوم‌هایی نزدیک به فلسفه است، مثل «کلاس‌ها باید عمیق باشند» یا «خطاها را با تعریف از میان بردارید»، و فهرستی از **red flag**ها، یعنی نشانه‌هایی که می‌گویند کدی پیچیده‌تر از لازم است (pp. 3–4). نویسنده پیشنهاد می‌کند کتاب را همراه با code review بخوانید، و هر اصل را با اعتدال به کار ببرید (p. 4).

## محتوای این پوشه

| مسیر | چه چیزی است |
|---|---|
| [`chapters/NN-*.md`](chapters/01-introduction.md) | یادداشت‌های فصل، **منبع حقیقت**. هر `.md` یک درس `.html` ساخته‌شده کنارش دارد |
| [`widgets/`](widgets/04-deep-and-shallow.html) | شبیه‌سازی‌های دست‌ساز، جاسازی‌شده در درس‌ها؛ هر کدام جدا هم باز می‌شود |
| [`lab/`](lab/05-http-params/README.md) | آزمایش‌های اجراشدنی Python با خروجی مورد انتظار |
| [`figures/`](figures/04-01.png) | شکل‌های خود کتاب، بیرون‌کشیده از EPUB |
| `index.html` | صفحه‌ی اصلی کتاب، ساخته‌شده از این README و فصل‌ها |

## کتاب چطور به هم وصل است

کتاب بخش‌بندی رسمی ندارد؛ گروه‌بندی زیر خوانش vault است:

- فصل‌های ۱ تا ۳ مسئله را می‌گذارند: پیچیدگی چیست، از کجا می‌آید، و چرا برنامه‌نویسی تاکتیکی آن را انباشته می‌کند.
- فصل‌های ۴ تا ۱۰ اصل‌های طراحی ماژول‌اند: ماژول عمیق، پنهان‌سازی اطلاعات، general-purpose بودن، لایه‌ها، پایین کشیدن پیچیدگی، جدا یا با هم، و خطاها.
- فصل ۱۱ روش است: هر طرح را دو بار بکشید.
- فصل‌های ۱۲ تا ۱۶ درباره‌ی commentها و نام‌ها، یعنی مستند کردن abstraction، و نگه داشتن طرح هنگام تغییر کد است.
- فصل‌های ۱۷ و ۱۸ یکدستی و واضح بودن کد را می‌گویند.
- فصل‌های ۱۹ تا ۲۲ اصل‌ها را روی روندهای رایج، performance و تشخیص آنچه مهم است می‌سنجند.

```mermaid
flowchart TB
    P["مسئله · فصل ۱ تا ۳: پیچیدگی و برنامه‌نویسی استراتژیک"] --> M["طراحی ماژول · فصل ۴ تا ۱۰"]
    M --> T["روش · فصل ۱۱: دو بار طراحی کنید"]
    M --> C["مستندسازی · فصل ۱۲ تا ۱۶: comment و نام و تغییر کد"]
    C --> O["خوانایی · فصل ۱۷ و ۱۸: یکدستی و کد واضح"]
    T --> O
    O --> W["کاربرد · فصل ۱۹ تا ۲۲: روندها، performance، آنچه مهم است"]
```

*نمودار خوانش vault است؛ کتاب خودش بخش ندارد.*

## فصل‌ها

| # | فصل | صفحه |
|---:|---|---|
| ۱ | [مقدمه](chapters/01-introduction.md) | ۱–۴ |
| ۲ | [ماهیت پیچیدگی](chapters/02-the-nature-of-complexity.md) | ۵–۱۲ |
| ۳ | [کدی که کار می‌کند کافی نیست](chapters/03-working-code-isnt-enough.md) | ۱۳–۱۸ |
| ۴ | [ماژول‌ها باید عمیق باشند](chapters/04-modules-should-be-deep.md) | ۱۹–۲۸ |
| ۵ | [پنهان‌سازی اطلاعات و نشت آن](chapters/05-information-hiding-and-leakage.md) | ۲۹–۳۸ |
| ۶ | [ماژول‌های general-purpose عمیق‌ترند](chapters/06-general-purpose-modules-are-deeper.md) | ۳۹–۵۰ |
| ۷ | [لایه‌ی دیگر، abstraction دیگر](chapters/07-different-layer-different-abstraction.md) | ۵۱–۶۰ |
| ۸ | [پیچیدگی را به پایین بکشید](chapters/08-pull-complexity-downwards.md) | ۶۱–۶۴ |
| ۹ | [با هم بهتر یا جدا؟](chapters/09-better-together-or-better-apart.md) | ۶۵–۷۶ |
| ۱۰ | [خطاها را با تعریف از میان بردارید](chapters/10-define-errors-out-of-existence.md) | ۷۷–۹۰ |
| ۱۱ | [دو بار طراحی کنید](chapters/11-design-it-twice.md) | ۹۱–۹۴ |
| ۱۲ | [چرا comment بنویسیم؟ چهار بهانه](chapters/12-why-write-comments-the-four-excuses.md) | ۹۵–۱۰۰ |
| ۱۳ | [آنچه comment باید بگوید: چیزی که از کد پیدا نیست](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md) | ۱۰۱–۱۲۰ |
| ۱۴ | [انتخاب نام‌ها](chapters/14-choosing-names.md) | ۱۲۱–۱۳۰ |
| ۱۵ | [اول comment را بنویسید](chapters/15-write-the-comments-first.md) | ۱۳۱–۱۳۶ |
| ۱۶ | [تغییر دادن کد موجود](chapters/16-modifying-existing-code.md) | ۱۳۷–۱۴۲ |
| ۱۷ | [یکدستی](chapters/17-consistency.md) | ۱۴۳–۱۴۶ |
| ۱۸ | [کد باید واضح باشد](chapters/18-code-should-be-obvious.md) | ۱۴۷–۱۵۲ |
| ۱۹ | [روندهای نرم‌افزار](chapters/19-software-trends.md) | ۱۵۳–۱۶۰ |
| ۲۰ | [طراحی برای performance](chapters/20-designing-for-performance.md) | ۱۶۱–۱۷۰ |
| ۲۱ | [تصمیم بگیرید چه چیزی مهم است](chapters/21-decide-what-matters.md) | ۱۷۱–۱۷۴ |
| ۲۲ | [جمع‌بندی](chapters/22-conclusion.md) | ۱۷۵–۱۷۶ |

شماره‌ها صفحه‌ی چاپی‌اند.

## مفهوم‌های کلیدی

این ایده‌ها در چند فصل برمی‌گردند؛ و هر سطر فصل‌هایی را می‌آورد که از آن می‌گویند. تعریف‌ها خلاصه‌های vault از توضیح‌های کتاب است.

| مفهوم | تعریف | فصل‌ها |
|---|---|---|
| **پیچیدگی** | هر چیزی در ساختار سیستم که فهمیدن و تغییر دادنش را سخت می‌کند؛ پیچیدگی را developer در لحظه‌ای مشخص و برای هدفی مشخص تجربه می‌کند. | [فصل ۱](chapters/01-introduction.md)، [فصل ۲](chapters/02-the-nature-of-complexity.md)، [فصل ۳](chapters/03-working-code-isnt-enough.md)، [فصل ۲۲](chapters/22-conclusion.md) |
| **change amplification، cognitive load و unknown unknowns** | سه نشانه‌ی پیچیدگی: تغییری ساده جاهای زیادی را عوض می‌کند؛ developer برای یک کار باید چیزهای زیادی بداند؛ و بدترینش، معلوم نیست کدام کد باید عوض شود. | [فصل ۲](chapters/02-the-nature-of-complexity.md)، [فصل ۱۲](chapters/12-why-write-comments-the-four-excuses.md) |
| **وابستگی و ابهام** | دو علت پیچیدگی: وابستگی یعنی کدی که جدا از کد دیگر فهمیده یا عوض نمی‌شود، و ابهام یعنی اطلاعات مهم واضح نیست. | [فصل ۲](chapters/02-the-nature-of-complexity.md)، [فصل ۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)، [فصل ۱۸](chapters/18-code-should-be-obvious.md) |
| **red flag** | نشانه‌ای که می‌گوید کدی احتمالاً پیچیده‌تر از لازم است؛ کتاب در هر فصل چند تا را نام می‌برد و فهرست همه‌شان در پایان کتاب است. | [فصل ۱](chapters/01-introduction.md)، [فصل ۴](chapters/04-modules-should-be-deep.md)، [فصل ۵](chapters/05-information-hiding-and-leakage.md)، [فصل ۲۲](chapters/22-conclusion.md) |
| **برنامه‌نویسی تاکتیکی و استراتژیک** | تاکتیکی یعنی کار انداختن سریع با میان‌بر، که پیچیدگی را انباشته می‌کند؛ استراتژیک یعنی هدف اصلی طراحی خوب است و حدود ۱۰ تا ۲۰ درصد زمان صرف بهتر کردنش می‌شود. | [فصل ۳](chapters/03-working-code-isnt-enough.md)، [فصل ۱۶](chapters/16-modifying-existing-code.md)، [فصل ۱۹](chapters/19-software-trends.md) |
| **ماژول عمیق و ماژول سطحی** | ماژول عمیق کارکرد زیادی را پشت interface ساده‌ای می‌پوشاند و ماژول سطحی interfaceی نسبت به کارکردش پیچیده دارد؛ هزینه‌ی ماژول interface آن است و سودش کارکردش. | [فصل ۴](chapters/04-modules-should-be-deep.md)، [فصل ۶](chapters/06-general-purpose-modules-are-deeper.md)، [فصل ۷](chapters/07-different-layer-different-abstraction.md)، [فصل ۱۵](chapters/15-write-the-comments-first.md) |
| **interface و abstraction** | interface هر چیزی است که developer ماژول دیگر باید بداند؛ abstraction دیدی ساده‌شده است که جزئیات بی‌اهمیت را کنار می‌گذارد، و اگر جزئیات مهم را کنار بگذارد دروغین است. | [فصل ۴](chapters/04-modules-should-be-deep.md)، [فصل ۷](chapters/07-different-layer-different-abstraction.md)، [فصل ۱۲](chapters/12-why-write-comments-the-four-excuses.md)، [فصل ۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md) |
| **classitis** | باور غلط «class بیشتر بهتر است» که به classهای سطحی زیاد و پیچیدگی کل سیستم می‌رسد. | [فصل ۴](chapters/04-modules-should-be-deep.md)، [فصل ۹](chapters/09-better-together-or-better-apart.md)، [فصل ۱۹](chapters/19-software-trends.md) |
| **پنهان‌سازی اطلاعات و نشت اطلاعات** | هر ماژول چند تصمیم طراحی را در پیاده‌سازی‌اش نگه می‌دارد و از interface بیرون نمی‌دهد؛ نشت یعنی یک تصمیم طراحی در بیش از یک ماژول منعکس شود. | [فصل ۵](chapters/05-information-hiding-and-leakage.md)، [فصل ۶](chapters/06-general-purpose-modules-are-deeper.md)، [فصل ۱۹](chapters/19-software-trends.md) |
| **temporal decomposition** | ساختن ماژول‌ها بر پایه‌ی ترتیب زمانی عملیات، که دانش یکسان را در چند ماژول پخش می‌کند. | [فصل ۵](chapters/05-information-hiding-and-leakage.md) |
| **general-purpose و special-purpose** | ماژول somewhat general-purpose interfaceی دارد که به چند کاربرد می‌خورد و کارکردی که به نیاز امروز شکل گرفته؛ معمولاً عمیق‌تر است، و کد special-purpose باید از آن جدا بماند. | [فصل ۶](chapters/06-general-purpose-modules-are-deeper.md)، [فصل ۹](chapters/09-better-together-or-better-apart.md) |
| **pass-through method و pass-through variable** | متدی که فقط آرگومان‌ها را به متد دیگری با signature مشابه می‌دهد، و متغیری که از زنجیره‌ای از متدها می‌گذرد بی‌آنکه میانی‌ها لازمش داشته باشند؛ هر دو نشانه‌ی تقسیم مسئولیت ناروشن میان لایه‌هاست. | [فصل ۷](chapters/07-different-layer-different-abstraction.md) |
| **پایین کشیدن پیچیدگی** | پیچیدگی مربوط به کارکرد ماژول را درون خود ماژول حل کنید تا کاربرانش نکشند؛ interface ساده مهم‌تر از پیاده‌سازی ساده است. | [فصل ۸](chapters/08-pull-complexity-downwards.md)، [فصل ۱۰](chapters/10-define-errors-out-of-existence.md) |
| **تعریف خطا از میان برداشتن** | معنای عملیات را طوری تعریف کنید که حالت خطا نماند، و جایی که نمی‌شود exception را mask کنید یا با یک handler در لایه‌ی بالاتر aggregate کنید. | [فصل ۱۰](chapters/10-define-errors-out-of-existence.md) |
| **design it twice** | پیش از انتخاب، چند طرح کاملاً متفاوت را بکشید و مقایسه کنید. | [فصل ۱۱](chapters/11-design-it-twice.md)، [فصل ۱۵](chapters/15-write-the-comments-first.md) |
| **comment و interface comment** | comment اطلاعاتی را ثبت می‌کند که در ذهن طراح است و در کد جا نمی‌شود؛ interface comment فقط آنچه را برای استفاده لازم است می‌گوید، و comment خوب یا دقت پایین‌تر از کد می‌دهد یا شهود بالاتر از آن. | [فصل ۱۲](chapters/12-why-write-comments-the-four-excuses.md)، [فصل ۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)، [فصل ۱۵](chapters/15-write-the-comments-first.md)، [فصل ۱۶](chapters/16-modifying-existing-code.md) |
| **comment به‌عنوان ابزار طراحی** | نوشتن comment پیش از کد abstraction را می‌سنجد؛ commentی که سخت نوشته می‌شود نشانه‌ی طرح ضعیف است. | [فصل ۱۵](chapters/15-write-the-comments-first.md)، [فصل ۱۶](chapters/16-modifying-existing-code.md) |
| **نام‌گذاری دقیق و یکدست** | نام خوب دقیق و بی‌ابهام است و برای یک هدف همیشه همان نام به کار می‌رود؛ سخت بودن انتخاب نام red flag است. | [فصل ۱۴](chapters/14-choosing-names.md)، [فصل ۱۷](chapters/17-consistency.md) |
| **یکدستی** | کارهای مشابه به شکل مشابه و کارهای متفاوت به شکل متفاوت انجام شوند؛ یکدستی اهرم شناختی می‌دهد و خطا را کم می‌کند. | [فصل ۱۷](chapters/17-consistency.md)، [فصل ۱۴](chapters/14-choosing-names.md) |
| **کد واضح** | کد وقتی واضح است که خواننده با یک خواندن سریع حدس درستی از رفتارش بزند؛ واضح بودن را خواننده تعیین می‌کند نه نویسنده، و code review آن را می‌سنجد. | [فصل ۱۸](chapters/18-code-should-be-obvious.md)، [فصل ۱۳](chapters/13-comments-should-describe-things-that-arent-obvious-from-the-code.md)، [فصل ۱۴](chapters/14-choosing-names.md) |
| **critical path** | کمینه‌ی کدی که در حالت رایج باید اجرا شود؛ طراحی حول آن، با یک آزمون برای همه‌ی حالت‌های خاص، هم ساده‌تر و هم سریع‌تر است. | [فصل ۲۰](chapters/20-designing-for-performance.md) |
| **آنچه مهم است** | آنچه مهم است را بشناسید، کمش کنید و برجسته‌اش کنید، و باقی را پنهان کنید. | [فصل ۲۱](chapters/21-decide-what-matters.md)، [فصل ۲۲](chapters/22-conclusion.md) |

## این یادداشت‌ها چطور نوشته شده‌اند

- **هر چه در یادداشت فصل بالای *فراتر از کتاب* است، کتاب را بازمی‌گوید**، با ارجاع صفحه. مواد افزوده، یعنی منبع‌های بیرونی و تفسیر vault، زیر *فراتر از کتاب* یا در کادرهای `> **Vault note:**` می‌نشیند.
- **شماره‌ی صفحه‌ها صفحه‌ی چاپی است**، از نقشه‌ی صفحه‌ی نسخه‌ی چاپی که در EPUB آمده. پیش‌گفتار شماره ندارد و با نامش ارجاع داده می‌شود.
- **کادرهای red flag کتاب** در یادداشت هر فصل همان‌جا می‌آیند که کتاب می‌آوردشان، و فهرست کامل آن‌ها و اصل‌های طراحی در *جمع‌بندی* (فصل ۲۲) است.
- فهرست بخش‌ها همان فهرست خود کتاب است.
- نمودارهای Mermaid خلاصه‌های vault‌اند و شکل‌های کتاب با برچسب و صفحه‌ی خودشان می‌آیند.
- پرسش‌ها و پاسخ‌های *خودتان را بسنجید* مال vault است و از همین یادداشت‌ها نوشته شده؛ و پاسخ‌ها صفحه می‌دهند.
- شبیه‌سازی‌ها و آزمایش‌ها پیاده‌سازی‌های خود vault از سازوکارهایی‌اند که کتاب شرح می‌دهد. هر کدام می‌گوید کدام صفحه‌ها را تصویر می‌کند و چه را ساده.

## منبع

- **منبع اصلی:** نسخه‌ی EPUB ویراست دوم *A Philosophy of Software Design*، نسخه‌ی ۲.۰، © ۲۰۱۸–۲۰۲۱ John K. Ousterhout، انتشارات Yaknyam Press؛ شماره‌ی ISBN نسخه‌ی چاپی ۹۷۸-۱-۷۳۲۱۰۲۲-۱-۷. فایل EPUB بیرون از کنترل version نگه داشته می‌شود؛ `.gitignore` را ببینید.
- **شماره‌ی صفحه:** فایل EPUB نقشه‌ی صفحه‌ی نسخه‌ی چاپی را دارد، یعنی ۱۸۵ صفحه، و `python3 scripts/pdf.py epub book.epub OUT.txt` متن را صفحه‌به‌صفحه می‌نویسد؛ پس `find` با `--offset 1` صفحه‌ی چاپی می‌دهد. نقشه چند جا مرز صفحه‌ها را از دست داده و چند صفحه را یکی کرده: ۱۱–۱۲، ۳۱–۳۳، ۴۹–۵۰، ۶۸–۷۰، ۹۳–۹۴، ۱۲۹–۱۳۰، ۱۳۵–۱۳۶، ۱۵۹–۱۶۰، ۱۶۷–۱۶۹ و ۱۸۰–۱۸۲. ارجاع به متنی که در این بازه‌هاست کل بازه را می‌آورد. نقشه با نسخه‌ی کاغذی مقایسه نشده.
- **فهرست مطالب:** برگرفته از صفحه‌ی Contents کتاب و فهرست ناوبری EPUB، که با هم می‌خوانند.
- **شکل‌ها:** تصویرهای خود EPUB‌اند، بدون برش، که `python3 scripts/pdf.py figure … --image` بیرون می‌کشد؛ ستون box در `figures.tsv` مسیر هر تصویر در EPUB را نگه می‌دارد.
- **ساختار:** پیش‌گفتار، ۲۲ فصل، index، و دو فهرست پایانی: *Summary of Design Principles* و *Summary of Red Flags*.
