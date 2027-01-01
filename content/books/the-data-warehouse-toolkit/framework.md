---
book: the-data-warehouse-toolkit
title: "چارچوب کتاب: از رویداد کسب‌وکار تا معماری قابل‌اتکا"
lang: fa
post_map: "نقشه‌ی فصل‌ها"
---

# چارچوب کتاب: از رویداد کسب‌وکار تا معماری قابل‌اتکا

[کتاب](README.md) · [فصل ۱ ←](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md)

این صفحه **سنتز خود vault** است، نه بخشی از کتاب. کتاب ۲۱ فصل دارد: دو فصل زبان و تکنیک می‌سازند، چهارده مطالعه‌ی موردی همان تکنیک‌ها را در business processهای متفاوت به کار می‌برند و پنج فصل پایانی آن‌ها را به lifecycle و مدل‌سازی و ETL و ecosystem داده وصل می‌کنند. این‌جا همان مسیر به صورت کل‌به‌جزء بازچیده شده است.

چارچوب سه لایه دارد. **نقشه‌ی کتاب** می‌گوید از اعلام grain تا انتشار معماری چه لایه‌هایی کنار هم قرار می‌گیرند. **پنج اصل** معیار خواندن همه‌ی مطالعه‌های موردی است. **راهنمای تصمیم و stack** می‌گوید هنگام یک مسئله‌ی واقعی کدام فصل را باز کنید و این اصول در کار روزمره‌ی تیم داده چگونه اجرا شوند. همه‌ی ادعاها به فصل‌ها لینک دارند و نام‌گذاری لایه‌ها مال vault است.

## تصویر کل

### کل کتاب در سه جمله

خوانش vault از کتاب، پیش از هر جزئی:

1. **مدل ابعادی از business process و grain آغاز می‌شود، نه از schema منبع یا تقاضای یک report.** Fact رویداد را در سطح atomic ثبت می‌کند و dimension زمینه‌ی قابل‌فهم و قابل‌فیلتر آن را می‌سازد ([۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md)، [۳](chapters/03-retail-sales.md)).
2. نکته: **Bus matrix و conformed dimension، مدل‌های جدا را به enterprise DW/BI تبدیل می‌کنند.** ساخت افزایشی بر اساس process، بدون اشتراک dimension و measure، به انباره‌های ناسازگار منجر می‌شود ([۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md)، [۴](chapters/04-inventory.md)، [۸](chapters/08-customer-relationship-management.md)).
3. **طراحی تمام نمی‌شود مگر این‌که تاریخ و کیفیت و تحویل و بهره‌برداری نیز قرارداد داشته باشند.** SCD و key pipeline و error event و recovery و latency، معنای عدد منتشرشده را به همان اندازه تعیین می‌کنند که star schema ([۵](chapters/05-procurement.md)، [۱۹](chapters/19-etl-subsystems-and-techniques.md)، [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).

### از کل به جزء

این صفحه مثل نقشه از دور به نزدیک خوانده می‌شود و هر بزرگ‌نمایی همان لایه‌ی قبلی را دقیق‌تر می‌کند:

```mermaid
flowchart TD
    Z1["سطح ۱، کل: مسیر رویداد تا انتشار و بهره‌برداری"] --> Z2["سطح ۲، نگاه: پنج اصل حاکم بر همه‌ی مطالعه‌های موردی"]
    Z2 --> Z3["سطح ۳، تصمیم: از مسئله‌ی مدل یا ETL به فصل و دام"]
    Z3 --> Z4["سطح ۴، کار: اصل‌ها در stack تیم داده"]
    Z4 --> Z5["سطح ۵، جزء: هر ۲۱ فصل و نقشش در چارچوب"]
```

## نقشه‌ی کتاب

### پنج لایه

*سطح ۱ از ۵: کل.*

کتاب رسماً بخش‌بندی ندارد؛ این پنج لایه خوانش vault از ترتیب و نقش فصل‌هاست. زبان و قرارداد، سپس قراردادهای تکرارشونده در صنعت‌ها، سپس مسیر ساخت و عملیات و در آخر بسط ecosystem قرار می‌گیرد. مطالعه‌های موردی پله‌ی جدا نیستند: هر کدام فشار تازه‌ای روی همان اصل‌های پایه وارد می‌کنند.

```mermaid
flowchart TD
    A["لایه‌ی زبان: هدف DW/BI و واژگان، فصل‌های ۱ و ۲"] --> B["لایه‌ی قرارداد: grain و fact و dimension و تاریخ، فصل‌های ۳ تا ۶"]
    B --> C["لایه‌ی بسط: رابطه و حساب و مشتری و صنعت، فصل‌های ۷ تا ۱۶"]
    C --> D["لایه‌ی ساخت: lifecycle و مدل‌سازی و ETL، فصل‌های ۱۷ تا ۲۰"]
    D --> E["لایه‌ی ecosystem: Big Data و governance، فصل ۲۱"]
    C -. "conformed dimension و bus matrix" .-> B
    D -. "کیفیت و کلید و تاریخ" .-> B
```

### لایه‌ها و پرسش‌هایشان

| لایه | پرسش اصلی | سازوکارهای کلیدی | فصل‌ها |
|---|---|---|---|
| زبان و هدف | DW/BI برای چه تصمیمی و با چه معماری ساخته می‌شود؟ | Business process و fact و dimension و star و bus matrix | [۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md)، [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) |
| قرارداد اندازه‌گیری | یک ردیف دقیقاً چه رویدادی است و چه تاریخی دارد؟ | Grain و سه نوع fact و SCD و degenerate dimension | [۳](chapters/03-retail-sales.md)–[۶](chapters/06-order-management.md) |
| بسط در business | رابطه و سلسله‌مراتب و measure در زمینه تازه چگونه مدل می‌شود؟ | Bridge و hierarchy و factless fact و conformed dimension و snapshot | [۷](chapters/07-accounting.md)–[۱۶](chapters/16-insurance.md) |
| ساخت و بهره‌برداری | مدل چگونه با کیفیت و قابلیت بازیابی منتشر می‌شود؟ | Lifecycle و specification و ۳۴ subsystem و CDC و key pipeline و real-time partition | [۱۷](chapters/17-kimball-dw-bi-lifecycle-overview.md)–[۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) |
| بسط ecosystem | نوع و latency تازه چگونه بدون از دست رفتن معنا و governance وارد می‌شود؟ | Data highway و backflow و durable key و structure در زمان analysis | [۲۱](chapters/21-big-data-analytics.md) |

## پنج اصل

*سطح ۲ از ۵: نگاه.*

هر اصل با یک زنجیره‌ی چهارتایی خوانده می‌شود: **دام** رایج، **اصلی** که آن را می‌بندد، **ابزاری** که اصل را عملی می‌کند و **نتیجه**. این اصول در فصل‌های صنعتی بارها با نام‌ها و مثال‌های متفاوت بازمی‌گردند.

```mermaid
flowchart TD
    T["دام: پیش‌فرضی که معنای مدل را می‌شکند"] --> M["اصل: قرارداد یا معیار تصمیم"]
    M --> X["ابزار: ساختار و فرایندی که اصل را اجرا می‌کند"]
    X --> R["نتیجه: داده‌ی قابل‌فهم و قابل‌اتکا برای تحلیل"]
```

### اصل ۱: Grain را پیش از table اعلام کن

```mermaid
flowchart TD
    A1["دام: شروع از ستون‌های source یا report درخواستی"] --> B1["اصل: معنای دقیق یک ردیف را پیش از طراحی بگو"]
    B1 --> C1["ابزار: چهار مرحله‌ی process و grain و dimension و fact"]
    C1 --> D1["نتیجه: measure و context هم‌سطح و query قابل‌پیش‌بینی"]
```

- **اعلام grain تعهد است، نه جمله‌ی تزئینی**؛ همه‌ی dimension و fact باید با همان سطح سازگار باشند و grain متفاوت fact table جدا می‌خواهد ([۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md)، [۳](chapters/03-retail-sales.md)).
- **داده‌ی atomic بیشترین آزادی تحلیل را نگه می‌دارد**؛ aggregate نباید جای observation اتمی را بگیرد، چون drill-down بعدی را ناممکن می‌کند ([۳](chapters/03-retail-sales.md)، [۱۱](chapters/11-telecommunications.md)).
- **نوع fact از رفتار process می‌آید**: transaction برای رویداد، periodic برای وضعیت در فواصل منظم و accumulating برای یک process با milestoneهای در حال تکمیل ([۴](chapters/04-inventory.md)، [۶](chapters/06-order-management.md)).

### اصل ۲: Dimension زمینه‌ی مشترک enterprise است

```mermaid
flowchart TD
    A2["دام: یک star مستقل برای هر درخواست و دپارتمان"] --> B2["اصل: dimension مشترک را به‌عنوان قرارداد integration بساز"]
    B2 --> C2["ابزار: bus matrix و conformed dimension و drill across"]
    C2 --> D2["نتیجه: تحلیل سراسری بدون join مستقیم fact به fact"]
```

- **ماتریس bus ساخت افزایشی را هماهنگ می‌کند**؛ ردیف process و ستون dimension، محل اشتراک و اولویت را پیش از ساخت نشان می‌دهد ([۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md)، [۱۶](chapters/16-insurance.md)).
- **هر dimension conform‌شده حداقل نام و معنای attribute مشترک دارد** و می‌تواند تدریجی گسترش یابد؛ این چسب integration در CRM و Big Data یکسان است ([۸](chapters/08-customer-relationship-management.md)، [۲۱](chapters/21-big-data-analytics.md)).
- **کوئری drill across نتیجه‌ی کوئری‌های جدا را با heading مشترک کنار هم می‌گذارد**؛ اتصال مستقیم factها می‌تواند grain و count را خراب کند ([۴](chapters/04-inventory.md)، [۱۵](chapters/15-electronic-commerce.md)).

### اصل ۳: تاریخ و رابطه را صریح مدل کن

```mermaid
flowchart TD
    A3["دام: overwrite همه‌ی تغییر یا ستون تکراری برای هر رابطه"] --> B3["اصل: semantics تاریخ و cardinality را در ساختار روشن کن"]
    B3 --> C3["ابزار: SCD و durable key و bridge و mini-dimension"]
    C3 --> D3["نتیجه: پاسخ as-was و as-is و رابطه‌ی قابل‌کوئری"]
```

- **نوع SCD بر اساس معنای تغییر انتخاب می‌شود**؛ type 1 اصلاح و نگاه جاری و type 2 حفظ نسخه‌ی تاریخی است و ترکیب‌های بعدی نیاز خاص را حل می‌کنند ([۵](chapters/05-procurement.md)، [۱۹](chapters/19-etl-subsystems-and-techniques.md)).
- **کلید durable هویت را از نسخه جدا می‌کند**؛ surrogate key هر نسخه می‌تواند تازه باشد در حالی که durable key ثابت، member را در طول تاریخ پیگیری می‌کند ([۳](chapters/03-retail-sales.md)، [۵](chapters/05-procurement.md)).
- **جدول bridge رابطه‌ی چندمقداری یا hierarchy متغیر را مدل می‌کند**؛ وزن‌دهی و double count باید آگاهانه مدیریت شود ([۷](chapters/07-accounting.md)، [۹](chapters/09-human-resources-management.md)، [۱۴](chapters/14-healthcare.md)).

### اصل ۴: معنا باید از ETL و کیفیت جان بگیرد

```mermaid
flowchart TD
    A4["دام: star درست با pipeline شکننده و خطای پنهان"] --> B4["اصل: قرارداد مدل را با کنترل کیفیت و بازیابی اجرا کن"]
    B4 --> C4["ابزار: CDC و screen و error event و key pipeline و checkpoint"]
    C4 --> D4["نتیجه: load کامل و قابل‌ردیابی و قابل‌تکرار"]
```

- **جدول dimension پیش از lookup در fact آماده می‌شود** و natural key با surrogate مؤثر در زمان رویداد تعویض می‌شود؛ current key برای late fact تاریخ را مخدوش می‌کند ([۱۹](chapters/19-etl-subsystems-and-techniques.md)، [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).
- **هر quality screen باید رویداد قابل‌تحلیل بسازد** و سیاست halt یا suspend یا tag صریح باشد؛ فقط موفق‌بودن job کامل‌بودن داده را نشان نمی‌دهد ([۱۹](chapters/19-etl-subsystems-and-techniques.md)).
- **اجرای load افزایشی باید خودکار و قابل‌بازیابی باشد**؛ raw staging و checkpoint و version control و dependency، خطای قابل‌پیش‌بینی و غافلگیرکننده را به فرایند عملیاتی تبدیل می‌کنند ([۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).

### اصل ۵: Latency و abstraction را با هزینه‌ی معنا بسنج

```mermaid
flowchart TD
    A5["دام: real-time یا format خام به‌عنوان هدف مستقل"] --> B5["اصل: تازگی و انعطاف را همراه quality و governance طراحی کن"]
    B5 --> C5["ابزار: سه سطح real-time و data highway و materialization"]
    C5 --> D5["نتیجه: هر cache وضعیت و اعتبار و مالکیت مشخص دارد"]
```

- **سه نوع تازگی daily و intra-day و instantaneous سه محصول متفاوت‌اند**؛ کاهش latency می‌تواند business rule screen و reconciliation را حذف کند و نتیجه را provisional یا حتی قابل‌ابطال کند ([۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).
- **مسیر data highway از raw تا history پنج cache با quality متفاوت دارد** و backflow، key و summary غنی را به cache زودتر برمی‌گرداند ([۲۱](chapters/21-big-data-analytics.md)).
- **تعیین structure در زمان analysis و virtualization برای exploration مفیدند**، ولی schema پایدار پس از validation می‌تواند materialize شود و governance در prototype نیز عقب نمی‌افتد ([۲۱](chapters/21-big-data-analytics.md)).

## از مسئله به فصل

*سطح ۳ از ۵: تصمیم.*

| موقعیت | اول بخوانید | بعد |
|---|---|---|
| یک report درخواست شده ولی grain روشن نیست | [۳](chapters/03-retail-sales.md#گام-دو-اعلام-grain) | [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md)، [۱۸](chapters/18-dimensional-modeling-process-and-tasks.md) |
| موجودی و فروش باید در یک تحلیل کنار هم بیایند | [۴](chapters/04-inventory.md#بررسی-drilling-across-روی-جدولهای-fact) | [۸](chapters/08-customer-relationship-management.md) |
| وضعیت سفارش در چند milestone تغییر می‌کند | [۶](chapters/06-order-management.md#بررسی-accumulating-snapshot-برای-pipeline-تحقق-سفارش) | [۴](chapters/04-inventory.md#جدول-fact-نوع-accumulating-snapshot) |
| تغییر attribute باید تاریخ را حفظ یا اصلاح کند | [۵](chapters/05-procurement.md#مبانی-slowly-changing-dimension) | [۱۹](chapters/19-etl-subsystems-and-techniques.md) |
| Hierarchy یا رابطه‌ی چندمقداری double count می‌سازد | [۷](chapters/07-accounting.md)، [۹](chapters/09-human-resources-management.md) | [۱۴](chapters/14-healthcare.md#بررسی-diagnosis-چندمقداری) |
| چند source تعریف متفاوت از customer دارند | [۸](chapters/08-customer-relationship-management.md#بررسی-conformity-جزئی-چند-customer-dimension) | [۲۱](chapters/21-big-data-analytics.md) |
| رویداد measure عددی ندارد ولی coverage مهم است | [۱۳](chapters/13-education.md#factless-fact) | [۳](chapters/03-retail-sales.md#جدول-fact-بدون-اندازهگیری) |
| باید scope و مسئولیت ساخت DW/BI را مشخص کرد | [۱۷](chapters/17-kimball-dw-bi-lifecycle-overview.md) | [۱۸](chapters/18-dimensional-modeling-process-and-tasks.md) |
| Load موفق است ولی ردیف گم یا key نادرست داریم | [۱۹](chapters/19-etl-subsystems-and-techniques.md#زیرسیستم-۱۴-surrogate-key-pipeline) | [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) |
| Business داده‌ی آنی می‌خواهد | [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) | [۲۱](chapters/21-big-data-analytics.md) |
| Event خام و ساختار ناشناخته باید تحلیل شود | [۲۱](chapters/21-big-data-analytics.md) | [۳](chapters/03-retail-sales.md)، [۱۹](chapters/19-etl-subsystems-and-techniques.md) |

## دام‌ها

1. **شروع از report یا source schema** به‌جای business process و grain ([۳](chapters/03-retail-sales.md)، [۱۸](chapters/18-dimensional-modeling-process-and-tasks.md)).
2. **مخلوط‌کردن grainها در یک fact** و قرار دادن total بالاتر در کنار observation اتمی ([۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).
3. **ساختن starهای مستقل بدون conformed dimension** و از دست دادن امکان drill across ([۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md)، [۴](chapters/04-inventory.md)).
4. نکته: **Overwrite بی‌قاعده‌ی تاریخ** یا استفاده‌ی current key برای fact دیررس ([۵](chapters/05-procurement.md)، [۱۹](chapters/19-etl-subsystems-and-techniques.md)).
5. **تکثیر fact برای رابطه‌ی چندمقداری** به‌جای bridge و سیاست وزن‌دهی روشن ([۱۴](chapters/14-healthcare.md)).
6. **یکی دانستن aggregate با منبع atomic** و از دست دادن جزئیات قابل‌تحلیل ([۳](chapters/03-retail-sales.md)، [۱۱](chapters/11-telecommunications.md)).
7. **یکی دانستن موفقیت job با کیفیت داده** بدون screen و reconciliation و error event ([۱۹](chapters/19-etl-subsystems-and-techniques.md)).
8. **اعتماد به cursor زمانی برای همه‌ی change** در حالی که hard delete سیگنالی ندارد ([۱۹](chapters/19-etl-subsystems-and-techniques.md)).
9. **موازی‌سازی فقط بر اساس dependency** و نادیده گرفتن رقابت network و I/O و memory ([۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).
10. **گفتن real-time بدون بیان provisional بودن** و correction و مسئولیت archive و recovery ([۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).
11. **به‌تأخیر انداختن governance تا پایان prototype** یا جداکردن آن از بقیه‌ی ecosystem ([۲۱](chapters/21-big-data-analytics.md)).

## در stack شما

*سطح ۴ از ۵: کار.*

هر اصل در [stack مرجع](../../../practice/reference-stack.md) یک جای مشخص دارد. این جدول برداشت vault است و کادر *In practice* هر فصل جزئیات بیشتری می‌دهد.

| بخش stack | اصل | فصل‌ها | یادآوری |
|---|---|---|---|
| لایه‌ی Gold و KPI در Metabase | ۱، ۲ | [۳](chapters/03-retail-sales.md#گام-دو-اعلام-grain)، [۴](chapters/04-inventory.md#بررسی-factهای-conformed) | grain هر table و تعریف measure و dimension مشترک باید مستقل از ظاهر dashboard روشن باشد |
| لایه‌های Bronze و Silver و Gold | ۱، ۴ | [۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md)، [۱۹](chapters/19-etl-subsystems-and-techniques.md) | Bronze آخرین حالت را برای rebuild دارد و تاریخ فقط در جدول‌های append-only می‌ماند؛ Silver پاک‌سازی و Gold قرارداد business را منتشر می‌کند |
| لودر dlt با cursor روی `update_date` | ۴ | [۱۹](chapters/19-etl-subsystems-and-techniques.md#زیرسیستم-۲-change-data-capture) | hard delete دیده نمی‌شود و checkpoint و reconciliation باید شکاف CDC را مدیریت کنند |
| dbt و Airflow | ۴ | [۱۸](chapters/18-dimensional-modeling-process-and-tasks.md)، [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) | `ref()` و retry و `delete_insert` و backfill بخشی از specification‌اند |
| کیفیت و reconciliation بین لایه‌ها | ۴ | [۶](chapters/06-order-management.md)، [۱۹](chapters/19-etl-subsystems-and-techniques.md#کیفیت-داده) | freshness و volume و uniqueness و tie-back باید نتیجه‌ی قابل‌تحلیل بسازند |
| پارتیشن ماهانه‌ی ClickHouse | ۱، ۵ | [۴](chapters/04-inventory.md)، [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) | grain منطقی از partition فیزیکی جداست و performance نباید تعریف رویداد را عوض کند |
| GitLab CI و Argo CD | ۴ | [۱۷](chapters/17-kimball-dw-bi-lifecycle-overview.md)، [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) | version و rollback و release باید logic و schema و dashboard را هم‌راستا نگه دارند |
| Authentik و encryption داده‌ی شخصی | ۳، ۵ | [۸](chapters/08-customer-relationship-management.md)، [۲۱](chapters/21-big-data-analytics.md) | دسترسی و کمینه‌سازی از ابتدای prototype اعمال می‌شود و token قطعی join را نگه می‌دارد |
| Prometheus و OpenTelemetry و Grafana | ۴، ۵ | [۱۹](chapters/19-etl-subsystems-and-techniques.md)، [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) | سلامت run و سلامت داده هر دو باید به table و run و log وصل شوند |

> **In practice:** در stack مرجع، backfill شش‌ماهه‌ی Gold از Bronze آغاز می‌شود، چون آخرین حالت ردیف‌ها آن‌جاست و منبع دوباره خوانده نمی‌شود؛ تاریخ گذشته‌ی یک ویژگی فقط از جدول append-only برمی‌گردد. مدل ابعادی و grain و version transformation در Git روشن می‌شود، هر ماه در staging ساخته و سنجیده و با `REPLACE PARTITION` جابه‌جا می‌شود و dimensionها پیش از fact کامل می‌شوند. Reconciliation با source و کیفیت key و freshness پیش از جابه‌جایی dashboard بررسی می‌شود؛ release از GitLab CI و Argo CD عبور می‌کند و rollback به نسخه‌ی قبلی ممکن است. اگر در همان زمان dashboard سریع‌تر روی Silver داده نشان دهد، وضعیت provisional و اصلاح بعدی با Gold باید صریح باشد ([۱۸](chapters/18-dimensional-modeling-process-and-tasks.md)–[۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).
>
> **Your turn:** پس از backfill، count ردیف برابر است ولی sum یک KPI با source تفاوت دارد. چرا count کافی نیست و اصلاح از کجا شروع می‌شود؟
>
> *Answer:* Count فقط حضور ردیف را می‌سنجد و duplicate یا grain مخلوط یا key نادرست و قاعده‌ی measure را آشکار نمی‌کند. از reconciliation measure و audit و error event و key lookup و نسخه‌ی transformation شروع کنید، سپس partition متأثر را idempotent بازسازی و پیش از انتشار دوباره tie-back کنید ([۶](chapters/06-order-management.md)، [۱۹](chapters/19-etl-subsystems-and-techniques.md)، [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md)).

## نقشه‌ی فصل‌ها

*سطح ۵ از ۵: جزء.*

| فصل | لایه | اصل | نقش در چارچوب |
|---|---|---|---|
| [۱](chapters/01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) | زبان و هدف | ۱، ۲ | هدف DW/BI و architecture و تفکیک fact از dimension |
| [۲](chapters/02-kimball-dimensional-modeling-techniques-overview.md) | زبان و هدف | ۱، ۲، ۳ | واژگان و الگوهای طراحی که در بقیه‌ی کتاب بازمی‌گردند |
| [۳](chapters/03-retail-sales.md) | قرارداد | ۱، ۲ | چهار مرحله‌ی طراحی، grain اتمی و factless fact فروش |
| [۴](chapters/04-inventory.md) | قرارداد | ۱، ۲ | سه نوع fact و semi-additive balance و مدل زنجیره‌ی ارزش |
| [۵](chapters/05-procurement.md) | قرارداد | ۳، ۴ | SCD نوع صفر تا هفت و تاریخ و چند transaction process |
| [۶](chapters/06-order-management.md) | قرارداد | ۱، ۳، ۴ | Accumulating snapshot و milestone و audit dimension |
| [۷](chapters/07-accounting.md) | بسط | ۱، ۳ | حساب و hierarchy و ledger و چند واحد اندازه‌گیری |
| [۸](chapters/08-customer-relationship-management.md) | بسط | ۲، ۳ | Customer integration و dedup و conformed attribute و MDM |
| [۹](chapters/09-human-resources-management.md) | بسط | ۱، ۳ | Employee dimension و hierarchy متغیر و bridge |
| [۱۰](chapters/10-financial-services.md) | بسط | ۱، ۲، ۳ | حساب و مشتری و snapshot و رابطه‌ی چندمقداری بانکی |
| [۱۱](chapters/11-telecommunications.md) | بسط | ۱، ۲ | Grain رویداد ارتباطی و حجم بالا و dimension مشترک |
| [۱۲](chapters/12-transportation.md) | بسط | ۱، ۳ | سفر و segment و وضعیت و رویداد حمل‌ونقل |
| [۱۳](chapters/13-education.md) | بسط | ۱، ۲ | Factless fact و coverage و process آموزشی |
| [۱۴](chapters/14-healthcare.md) | بسط | ۲، ۳ | Patient و provider و bridge و چند business process |
| [۱۵](chapters/15-electronic-commerce.md) | بسط | ۱، ۲ | Clickstream و session و funnel و drill across |
| [۱۶](chapters/16-insurance.md) | بسط | ۱، ۲، ۳ | Policy و claim و bus matrix و snapshot بیمه |
| [۱۷](chapters/17-kimball-dw-bi-lifecycle-overview.md) | ساخت | ۱، ۲، ۴ | Lifecycle از business requirement تا deployment و growth |
| [۱۸](chapters/18-dimensional-modeling-process-and-tasks.md) | ساخت | ۱، ۲ | فرایند مدل‌سازی و source-to-target mapping و specification |
| [۱۹](chapters/19-etl-subsystems-and-techniques.md) | ساخت | ۳، ۴ | سی و چهار capability برای extract و quality و delivery و management |
| [۲۰](chapters/20-etl-system-design-and-development-process-and-tasks.md) | ساخت | ۴، ۵ | برنامه‌ی ده‌مرحله‌ای ETL و load تاریخی و افزایشی و real-time |
| [۲۱](chapters/21-big-data-analytics.md) | Ecosystem | ۲، ۳، ۵ | Data highway و dimensionalize و durable key و governance |
