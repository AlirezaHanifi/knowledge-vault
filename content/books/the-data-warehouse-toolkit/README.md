---
title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling"
short_title: "Kimball Toolkit"
edition: "3rd"
authors: ["Ralph Kimball", "Margy Ross"]
publisher: "John Wiley & Sons"
year: 2013
pages: 601
isbn_print: "978-1-118-53080-1"
isbn_online: "978-1-118-53077-1"
toc_source: "Book PDF bookmarks (Wiley, third edition)"
toc_verified: "2026-12-04"
source_file: "book.pdf (kept locally, gitignored; 601 PDF pages; printed page = PDF page − 36)"
cover: "cover.jpg"
topic: data-engineering
lang: fa
---

# The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition

**نسخه‌ی تعاملی را با باز کردن [`index.html`](index.html) در مرورگر ببینید**: برای هر فصل یک درس اسلایدبه‌اسلاید با شکل‌های خود کتاب، نمودار، پیوند به کار روزمره و خودسنجی. یادداشت‌های Markdown روی GitHub هم خوانا هستند.

## درباره‌ی کتاب

ویراست سوم کتاب Ralph Kimball و Margy Ross در سال ۲۰۱۳، مرجع روش Kimball برای مدل‌سازی ابعادی و ساختن سیستم DW/BI است. کتاب از هدف‌های کسب‌وکار و واژگان fact و dimension شروع می‌کند، تکنیک‌های طراحی را فهرست می‌کند، آن‌ها را در مطالعه‌های موردی از فروش و موجودی تا بیمه و تجارت الکترونیک به کار می‌برد و در پایان چرخه‌ی حیات، مدل‌سازی، ETL و Big Data را پوشش می‌دهد. تمرکز اصلی، انتشار داده‌ی atomic در قالبی قابل‌فهم و سریع و یکپارچه با conformed dimension است.

## محتوای این پوشه

| مسیر | چیست |
|---|---|
| [`chapters/NN-*.md`](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) | یادداشت فصل‌ها، **منبع اصلی**؛ کنار هر فایل یک درس `.html` ساخته می‌شود |
| [`figures/`](figures/01-02.png) | شکل‌های برش‌خورده از خود کتاب؛ مختصات هر برش در `figures/figures.tsv` ثبت است |
| [`widgets/`](widgets/03-grain.html) | شبیه‌سازهای فارسی و آفلاین برای انتخاب grain، سه نوع fact table و SCD |
| [`framework.md`](framework.md) | سنتز کل‌به‌جزء خود vault؛ `framework.html` نسخه‌ی اسلایدی ساخته‌شده از آن است |
| `index.html` | صفحه‌ی کتاب که از همین README و فصل‌ها ساخته می‌شود |

## کتاب چطور به هم وصل است

کتاب بخش‌بندی رسمی ندارد. این چهار گروه **نقشه‌ی مطالعه‌ی خود vault** بر اساس ترتیب و نقش فصل‌هاست.

```mermaid
flowchart TB
    subgraph F["پایه‌ها: چرا و با چه زبانی"]
      direction RL
      C1["فصل ۱: هدف‌ها و معماری"] --> C2["فصل ۲: فهرست تکنیک‌ها"]
    end
    subgraph C["مطالعه‌های موردی: تکنیک‌ها در زمینه‌ی واقعی"]
      direction RL
      C3["فصل ۳ تا ۶: فروش و زنجیره‌ی تأمین"] --> C7["فصل ۷ تا ۹: مالی و مشتری و کارکنان"]
      C7 --> C10["فصل ۱۰ تا ۱۶: صنعت‌های دیگر"]
    end
    subgraph D["ساختن و بهره‌برداری"]
      direction RL
      C17["فصل ۱۷ و ۱۸: چرخه‌ی حیات و مدل‌سازی"] --> C19["فصل ۱۹ و ۲۰: زیرسیستم‌ها و فرایند ETL"]
    end
    C21["فصل ۲۱: Big Data و تداوم اصول"]
    F --> C --> D --> C21
```

مطالعه‌های موردی تکنیک‌های یکسان را در شرایط تازه تکرار می‌کنند: grain و سه نوع fact در فروش و موجودی، conformed dimension در زنجیره‌ی ارزش، SCD در تدارکات، سلسله‌مراتب در حسابداری، bridge در مشتری و بانک و درمان، و در نهایت همه‌ی آن‌ها در ETL به یک فرایند قابل‌اجرا تبدیل می‌شوند.

## فصل‌ها

| # | فصل | صفحه‌ها |
|---:|---|---|
| ۱ | [مقدمه‌ای بر انبار داده، هوش تجاری و مدل‌سازی ابعادی](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) | ۱–۳۵ |
| ۲ | [مرور تکنیک‌های مدل‌سازی ابعادی Kimball](chapters/02-kimball-dimensional-modeling-techniques-overview.md) | ۳۷–۶۸ |
| ۳ | [فروش خرده‌فروشی](chapters/03-retail-sales.md) | ۶۹–۱۰۹ |
| ۴ | [موجودی](chapters/04-inventory.md) | ۱۱۱–۱۳۹ |
| ۵ | [تدارکات](chapters/05-procurement.md) | ۱۴۱–۱۶۵ |
| ۶ | [مدیریت سفارش](chapters/06-order-management.md) | ۱۶۷–۱۹۹ |
| ۷ | [حسابداری](chapters/07-accounting.md) | ۲۰۱–۲۲۷ |
| ۸ | [مدیریت ارتباط با مشتری](chapters/08-customer-relationship-management.md) | ۲۲۹–۲۶۱ |
| ۹ | [مدیریت منابع انسانی](chapters/09-human-resources-management.md) | ۲۶۳–۲۷۹ |
| ۱۰ | [خدمات مالی](chapters/10-financial-services.md) | ۲۸۱–۲۹۶ |
| ۱۱ | [مخابرات](chapters/11-telecommunications.md) | ۲۹۷–۳۱۰ |
| ۱۲ | [حمل‌ونقل](chapters/12-transportation.md) | ۳۱۱–۳۲۴ |
| ۱۳ | [آموزش](chapters/13-education.md) | ۳۲۵–۳۳۶ |
| ۱۴ | [مراقبت‌های بهداشتی](chapters/14-healthcare.md) | ۳۳۹–۳۵۲ |
| ۱۵ | [تجارت الکترونیک](chapters/15-electronic-commerce.md) | ۳۵۳–۳۷۳ |
| ۱۶ | [بیمه](chapters/16-insurance.md) | ۳۷۵–۴۰۱ |
| ۱۷ | [مرور چرخه‌ی حیات DW/BI در روش Kimball](chapters/17-kimball-dw-bi-lifecycle-overview.md) | ۴۰۳–۴۲۷ |
| ۱۸ | [فرایند و کارهای مدل‌سازی ابعادی](chapters/18-dimensional-modeling-process-and-tasks.md) | ۴۲۹–۴۴۲ |
| ۱۹ | [زیرسیستم‌ها و تکنیک‌های ETL](chapters/19-etl-subsystems-and-techniques.md) | ۴۴۳–۴۹۶ |
| ۲۰ | [فرایند و کارهای طراحی و توسعه‌ی سیستم ETL](chapters/20-etl-system-design-and-development-process-and-tasks.md) | ۴۹۷–۵۲۶ |
| ۲۱ | [تحلیل Big Data](chapters/21-big-data-analytics.md) | ۵۲۷–۵۴۲ |

شماره‌ها صفحه‌ی چاپی‌اند و صفحه‌های خالی میان فصل‌ها در بازه نیامده‌اند. مقدمه‌ی کتاب پیش از فصل ۱ و index پس از فصل ۲۱ قرار دارد.

## مفهوم‌های کلیدی

تعریف‌ها خلاصه‌ی vault از توضیح کتاب‌اند؛ هر ردیف فصل‌هایی را که مفهوم را معرفی یا عمیق می‌کنند نشان می‌دهد.

| مفهوم | تعریف | فصل‌ها |
|---|---|---|
| Business process | فعالیت operational که رویداد اندازه‌گیری تولید می‌کند و واحد اصلی طراحی و اولویت‌بندی DW/BI است، نه دپارتمان یا گزارش منفرد. | [۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) · [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۴](chapters/04-inventory.md) |
| Grain | قرارداد دقیق درباره‌ی این‌که یک ردیف fact چه چیزی را نمایش می‌دهد؛ dimension و fact باید با آن سازگار باشند و grain متفاوت جدول جدا می‌خواهد. | [۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) · [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۳](chapters/03-retail-sales.md) |
| Fact table | جدول اندازه‌گیری‌های رویداد با کلیدهای زمینه؛ در سه نوع transaction و periodic snapshot و accumulating snapshot رفتار متفاوت دارد. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۳](chapters/03-retail-sales.md) · [۴](chapters/04-inventory.md) |
| Dimension table | جدول زمینه‌ی توصیفی رویداد که فیلتر و گروه‌بندی و برچسب تحلیل را می‌سازد و معمولاً پهن و denormalized است. | [۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) · [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۳](chapters/03-retail-sales.md) |
| Surrogate key | کلید ساده و تحت کنترل انبار برای هر نسخه‌ی dimension، مستقل از natural key منبع و مناسب ردیابی تاریخ. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۳](chapters/03-retail-sales.md) · [۱۹](chapters/19-etl-subsystems-and-techniques.md) |
| Durable key | شناسه‌ی پایدار هویت یک عضو dimension که با وجود چند ردیف type 2 یا تغییر natural key ثابت می‌ماند. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۳](chapters/03-retail-sales.md) · [۵](chapters/05-procurement.md) |
| Conformed dimension | Dimension با نام و domain مشترک در چند مدل که یکپارچه‌سازی، drill across و استفاده‌ی دوباره را ممکن می‌کند. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۴](chapters/04-inventory.md) · [۸](chapters/08-customer-relationship-management.md) |
| Bus matrix | ماتریس business processها در ردیف و dimensionها در ستون؛ نقشه‌ی ساختن افزایشی و ابزار گفت‌وگو درباره‌ی یکپارچگی و اولویت. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۴](chapters/04-inventory.md) · [۱۶](chapters/16-insurance.md) |
| Slowly changing dimension | خانواده‌ی تکنیک‌های نوع صفر تا هفت برای نگه داشتن یا بازنویسی تاریخ ویژگی و پشتیبانی از نگاه as-was یا as-is. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۵](chapters/05-procurement.md) · [۱۹](chapters/19-etl-subsystems-and-techniques.md) |
| Factless fact | جدولی که وقوع رویداد یا coverage را با کلیدهای dimension ثبت می‌کند، حتی اگر اندازه‌گیری عددی نداشته باشد. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۳](chapters/03-retail-sales.md) · [۱۳](chapters/13-education.md) |
| Bridge table | جدول واسط برای dimension چندمقداری یا سلسله‌مراتب ragged که رابطه‌ی پیچیده را با SQL استاندارد قابل‌کوئری می‌کند. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۷](chapters/07-accounting.md) · [۱۴](chapters/14-healthcare.md) |
| Drill across | اجرای کوئری جدا روی factها و هم‌ردیف کردن نتیجه‌ها با ویژگی conformed مشترک، به‌جای join مستقیم fact به fact. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۴](chapters/04-inventory.md) · [۸](chapters/08-customer-relationship-management.md) |
| Degenerate dimension | شناسه‌ی معناداری مانند شماره‌ی تراکنش که در fact می‌ماند ولی جدول dimension مستقل ندارد. | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) · [۳](chapters/03-retail-sales.md) · [۶](chapters/06-order-management.md) |
| ETL | ناحیه‌ی پردازش پشت صحنه برای extract و cleansing و conform و load؛ کاربر نهایی فقط ناحیه‌ی presentation آماده را کوئری می‌کند. | [۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) · [۱۹](chapters/19-etl-subsystems-and-techniques.md) · [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) |
| Lifecycle | مسیر Kimball از business requirement و architecture و مدل و ETL و BI تا deployment و نگهداری و رشد؛ مسیرها موازی و وابسته‌اند، نه پروژه‌ی یک‌باره. | [۱۷](chapters/17-kimball-dw-bi-lifecycle-overview.md) · [۱۸](chapters/18-dimensional-modeling-process-and-tasks.md) |
| CDC | سازوکار تشخیص insert و update و delete از load قبلی؛ timestamp یا cursor به‌تنهایی hard delete و برخی تغییرهای غیرعادی را نمی‌بیند. | [۱۹](chapters/19-etl-subsystems-and-techniques.md) · [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) |
| Quality screen | آزمون column یا structure یا business rule در جریان ETL با اقدام توقف یا تعلیق یا برچسب؛ خروجی تشخیصی آن باید قابل‌تحلیل بماند. | [۱۹](chapters/19-etl-subsystems-and-techniques.md) · [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) |
| Error event schema | مدل ابعادی ثبت خطای quality screen و fieldهای مشارکت‌کننده که خطا را از پیام log به داده‌ی قابل‌کوئری تبدیل می‌کند. | [۱۹](chapters/19-etl-subsystems-and-techniques.md) |
| Lineage و dependency | ردیابی خروجی به منبع و transformationهای upstream در برابر ردیابی منبع به table و reportهای downstream برای تحلیل اثر تغییر. | [۱۹](chapters/19-etl-subsystems-and-techniques.md) · [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) |
| Real-time partition | برش داغ و هم‌grain با fact تاریخی برای فعالیت پس از آخرین load، با index بسیار سبک و ترجیحاً در memory؛ نتیجه ممکن است provisional باشد. | [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) |
| Data highway | مسیر چندcacheه از raw source تا warehouse با latency و quality فزاینده و backflow کلید و زمینه و خلاصه به cacheهای زودتر. | [۲۱](chapters/21-big-data-analytics.md) |

## این یادداشت‌ها چطور نوشته شده‌اند

- **هر چیزی که در یادداشت یک فصل بالای *فراتر از کتاب* است، خود کتاب را بازگو می‌کند** و ارجاع به صفحه‌ی چاپی دارد. تفسیر و مطلب بیرونی زیر *فراتر از کتاب* یا در کادر `> **Vault note:**` می‌آید.
- فهرست بخش‌های هر فصل همان سلسله‌مراتب bookmarkهای PDF است؛ عنوان‌ها برای خواندن فارسی ترجمه شده‌اند و شماره‌ها صفحه‌ی چاپی‌اند.
- شکل‌ها از PDF خود کتاب برش خورده‌اند و برچسب و صفحه‌ی چاپی دارند. نمودارهای Mermaid، سنتز vault از همان صفحه‌های ارجاع‌شده‌اند.
- پرسش‌ها و پاسخ‌های *خودتان را بسنجید* مال vault است و از یادداشت‌ها ساخته شده؛ کادرهای `> **In practice:**` فقط به stack عمومی در `practice/reference-stack.md` وصل می‌شوند.
- شبیه‌سازی‌ها و آزمایش‌ها، در صورت حضور، پیاده‌سازی خود vault از سازوکار کتاب‌اند و صفحه‌ها و ساده‌سازی‌هایشان را اعلام می‌کنند.

## منبع

- **منبع اصلی:** PDF ناشر Wiley از ویراست سوم، ۲۰۱۳، با ۶۰۱ صفحه‌ی PDF. شماره‌ی صفحه‌ی چاپی برابر شماره‌ی صفحه‌ی PDF منهای ۳۶ است؛ فصل ۱ در صفحه‌ی PDF شماره‌ی ۳۷ با صفحه‌ی چاپی ۱ شروع می‌شود.
- **فهرست مطالب:** از bookmarkهای PDF استخراج و با صفحه‌های Contents خود کتاب تطبیق داده شده؛ عنوان و شماره‌ی فصل و بخش‌ها و صفحه‌ها بر اساس همین منبع‌اند.
- **ساختار:** مقدمه، ۲۱ فصل و index؛ کتاب بخش‌بندی رسمی ندارد و گروه‌بندی نقشه‌ی بالا مال vault است.
- **فایل محلی:** فایل `book.pdf` طبق `.gitignore` بیرون از version control نگه داشته می‌شود و `cover.jpg` از صفحه‌ی نخست همین PDF ساخته شده است.
