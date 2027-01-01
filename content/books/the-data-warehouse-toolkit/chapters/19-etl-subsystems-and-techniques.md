---
book: the-data-warehouse-toolkit
chapter: 19
title: "ETL Subsystems and Techniques"
pages: "443–496"
translated_title: "زیرسیستم‌ها و تکنیک‌های ETL"
lang: fa
---

# فصل ۱۹: زیرسیستم‌ها و تکنیک‌های ETL

[فصل ۱۸: فرایند و کارهای مدل‌سازی ابعادی →](18-dimensional-modeling-process-and-tasks.md) · [کتاب](../README.md) · [فصل ۲۰: فرایند و کارهای طراحی و توسعه‌ی ETL ←](20-etl-system-design-and-development-process-and-tasks.md)

## خلاصه

فصل ۱۹ ETL را از سه حرف ساده به معماری ۳۴ زیرسیستم گسترش می‌دهد: سه برای extract، پنج برای cleaning و conforming، سیزده برای delivery و سیزده برای management. کیفیت و امنیت و lineage و recovery و metadata کنار transformation قرار می‌گیرند. Error event schema خطا را به داده‌ی قابل‌تحلیل تبدیل می‌کند و surrogate key pipeline، SCD manager و dimension/fact provider مسیر ساخت مدل ابعادی قابل‌اعتماد را مشخص می‌کنند.

## نکته‌های کلیدی

- **نیازها پیش از ساختار ETL می‌آیند**: business و compliance و quality و security و integration و latency و archive و BI interface و skill و license هر یک می‌توانند show-stopper باشند (pp. 444–449).
- **مرحله‌ی extract فقط خواندن source نیست**: profiling برای go/no go، CDC برای همه‌ی insert و edit و delete و extract برای انتقال قابل‌تکرار و امن لازم است (pp. 450–455).
- **هر quality screen هم تشخیص دارد و هم اقدام**: column و structure و business rule خطا را می‌یابند و halt یا suspend یا tag را انتخاب می‌کنند؛ error event schema همه را ثبت می‌کند (pp. 456–460).
- **مرحله‌ی delivery قراردادهای مدل را اجرا می‌کند**: SCD و surrogate key و hierarchy و bridge و late arriving data و aggregate و OLAP و propagation زیرسیستم مستقل دارند (pp. 463–482).
- **جدول dimension پیش از fact به‌روز می‌شود**: natural key ورودی با key معتبر در زمان رویداد جایگزین می‌شود تا referential integrity حفظ شود (pp. 475–477).
- **سیستم ETL در production باید قابل‌اتکا و قابل‌بازیابی باشد**: scheduler و backup و restart و version control و monitoring و security و compliance و metadata شرط reliability و availability و manageability‌اند (pp. 483–496).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش جمع‌آوری requirementها — p. 444
  - بخش نیاز business — p. 444
  - بخش compliance — p. 445
  - بخش کیفیت داده — p. 445
  - بخش security — p. 446
  - بخش یکپارچه‌سازی داده — p. 446
  - بخش data latency — p. 447
  - بخش archive و lineage — p. 447
  - بخش interface تحویل BI — p. 448
  - بخش مهارت موجود — p. 448
  - بخش legacy license — p. 449
- بخش سی و چهار زیرسیستم ETL — p. 449
- بخش استخراج و ورود داده به warehouse — p. 450
  - بخش زیرسیستم ۱: data profiling — p. 450
  - بخش زیرسیستم ۲: change data capture — p. 451
  - بخش زیرسیستم ۳: extract system — p. 453
- بخش cleaning و conforming داده — p. 455
  - بخش بهبود فرهنگ و فرایند کیفیت داده — p. 455
  - بخش زیرسیستم ۴: data cleansing — p. 456
  - بخش زیرسیستم ۵: error event schema — p. 458
  - بخش زیرسیستم ۶: audit dimension assembler — p. 460
  - بخش زیرسیستم ۷: deduplication — p. 460
  - بخش زیرسیستم ۸: conforming — p. 461
- بخش delivery و آماده‌سازی برای presentation — p. 463
  - بخش زیرسیستم ۹: SCD manager — p. 464
  - بخش زیرسیستم ۱۰: surrogate key generator — p. 469
  - بخش زیرسیستم ۱۱: hierarchy manager — p. 470
  - بخش زیرسیستم ۱۲: special dimensions manager — p. 470
  - بخش زیرسیستم ۱۳: fact table builder — p. 473
  - بخش زیرسیستم ۱۴: surrogate key pipeline — p. 475
  - بخش زیرسیستم ۱۵: multivalued dimension bridge builder — p. 477
  - بخش زیرسیستم ۱۶: late arriving data handler — p. 478
  - بخش زیرسیستم ۱۷: dimension manager — p. 479
  - بخش زیرسیستم ۱۸: fact provider — p. 480
  - بخش زیرسیستم ۱۹: aggregate builder — p. 481
  - بخش زیرسیستم ۲۰: OLAP cube builder — p. 481
  - بخش زیرسیستم ۲۱: data propagation manager — p. 482
- بخش مدیریت محیط ETL — p. 483
  - بخش زیرسیستم ۲۲: job scheduler — p. 483
  - بخش زیرسیستم ۲۳: backup system — p. 485
  - بخش زیرسیستم ۲۴: recovery و restart — p. 486
  - بخش زیرسیستم ۲۵: version control — p. 488
  - بخش زیرسیستم ۲۶: version migration — p. 488
  - بخش زیرسیستم ۲۷: workflow monitor — p. 489
  - بخش زیرسیستم ۲۸: sorting system — p. 490
  - بخش زیرسیستم ۲۹: lineage و dependency analyzer — p. 490
  - بخش زیرسیستم ۳۰: problem escalation — p. 491
  - بخش زیرسیستم ۳۱: parallelizing و pipelining — p. 492
  - بخش زیرسیستم ۳۲: security system — p. 492
  - بخش زیرسیستم ۳۳: compliance manager — p. 493
  - بخش زیرسیستم ۳۴: metadata repository manager — p. 495
- بخش جمع‌بندی — p. 496

## یادداشت‌ها

مرحله‌ی ETL سهم نامتناسبی از زمان DW/BI را می‌گیرد، چون requirement و source و budget و window و skill هم‌زمان فشار می‌آورند. پاسخ «بستگی دارد» نباید به spaghetti از table و script و trigger و schedule تبدیل شود. ۳۴ subsystem فهرست مشترک برای طراحی ساختاریافته‌اند، نه دستور خرید ۳۴ محصول (pp. 443–444).

### جمع‌آوری requirementها

پیش از design باید برای ده حوزه پاسخ کوتاه داشت. بیشتر requirementها constraint هستند؛ آزادی طراح درون این مرزها معنا دارد و هر حوزه می‌تواند پروژه را متوقف کند (p. 444).

#### نیاز business

متریک هدف و drill-down و drill-across لازم برای فهم چرایی تغییر فهرست می‌شود. Business need منبع و transformation را هدایت می‌کند؛ ETL بدون این فهرست فقط داده جابه‌جا می‌کند (p. 444).

#### Compliance

مشخص کنید کدام داده و گزارش مشمول مقررات است و برای chain of custody چه ورودی و تبدیلی را باید نگه دارید. نسخه‌ی آنلاین و آفلاین، مدت نگهداری، و راه اثبات این‌که داده درست و کامل است و دست‌کاری نشده را با واحد حقوقی یا مسئول compliance و تیم BI تعیین کنید (p. 445).

#### کیفیت داده

داده‌ی با کیفیت غیرقابل‌قبول و توافق اصلاح در source فهرست می‌شود. یافته‌ی profiling که باید مداوم monitor و flag شود نیز مشخص می‌گردد؛ کیفیت به‌سبب توزیع source و نیاز integration و compliance مسئله‌ی مدیریتی است (p. 445).

#### Security

این‌جا دو هدف روبه‌روی هم‌اند: warehouse می‌خواهد داده را به همه برساند و امنیت می‌خواهد هر کس فقط به اندازه‌ی نیازش ببیند. با مدیریت ارشد و مسئول امنیت روشن کنید کدام داده حساس یا خصوصی است. رسانه‌ی backup به اندازه‌ی رمز عبور آنلاین مهم است؛ برداشتن آن خودش یک نفوذ کامل است (p. 446).

#### یکپارچه‌سازی داده

یک conformed dimension ویژگی و مقدار مشترک برای drill across می‌دهد، و conformed fact تعریف مشترک KPI تا تفاضل و نسبت‌ها معنا داشته باشند. ماتریس bus نشان می‌دهد یکپارچگی از کجا شروع شود، مدیران به چه چیزی متعهد شده‌اند و مسئول ETL هر فرایند کیست. MDM هم لزوماً همه‌ی سیستم‌های operational را نمی‌پوشاند (pp. 446–447).

#### Data latency

مقدار latency سرعت رسیدن source به user است و architecture را تعیین می‌کند. Batch با الگوریتم و parallelism سریع‌تر می‌شود، ولی نیاز بسیار فوری تغییر پارادایم به microbatch یا streaming است و تقریباً همه‌ی pipeline را بازپیاده‌سازی می‌کند. Demand روزانه تا آنی و trade-off کیفیت باید صریح باشد (p. 447).

#### بررسی Archive و lineage

کتاب می‌گوید پس از هر مرحله داده را در staging بنویسید: پس از extract، پس از پاک‌سازی و conform، و پس از تحویل. این داده را هم archive کنید، مگر آگاهانه تصمیم بگیرید لازم نیست؛ برگرداندن از رسانه معمولاً ساده‌تر از اجرای دوباره‌ی extract و منطق قدیمی است. کنار هر archive مبدأ، گام‌های پردازش، مدت نگهداری و محدودیت‌ها را بنویسید (pp. 447–448).

#### بررسی Interface تحویل BI

تیم ETL و مدل‌ساز با هم مسئول‌اند که محتوا و ساختار برای BI ساده و سریع باشد. تحویل دادن یک مدل فیزیکی normalized و رفتن، خطاست. فهرست کنید چه fact و dimensionی در دسترس است و سر کدام cube، ساختار خاص، index و aggregate توافق شده است (p. 448).

#### مهارت موجود

طراحی به مهارتی که تیم واقعاً دارد وابسته است: سیستم‌عامل، ابزار ETL، زبان اسکریپت، SQL، DBMS و OLAP. انتخاب میان کد دستی و ابزار آماده فقط بحث license نیست؛ پشتیبانی بلندمدت هم دارد. معماری را روی مهارتی که تیم نمی‌شناسد نسازید (pp. 448–449).

#### Legacy license

داشتن license موجود ممکن است مزیت محیطی یا محدودیت غلط باشد. باید روشن شود استفاده exclusive الزام است یا توصیه؛ چالش آن با مدیریت نیازمند مورد مستند و پذیرش تصمیم نهایی است (p. 449).

### سی و چهار زیرسیستم ETL

چهار ناحیه، مسیر کامل را می‌سازند: subsystem ۱ تا ۳ extracting، ۴ تا ۸ cleaning/conforming، ۹ تا ۲۱ delivering و ۲۲ تا ۳۴ managing. فصل ۱۹ همه را معرفی و فصل ۲۰ انتخاب و پیاده‌سازی متناسب هر وضعیت را شرح می‌دهد (pp. 449–450).

### استخراج و ورود داده به warehouse

این ناحیه source را می‌فهمد و داده را به محیطی می‌آورد که ETL مستقل از operational system روی آن کار کند (p. 450).

#### زیرسیستم ۱: data profiling

کار profiling با کوئری واقعی نشان می‌دهد داده چه محتوا و ساختاری دارد و چقدر یکدست است. دو فایده دارد: زود می‌گوید این منبع اصلاً به درد می‌خورد یا نه، و پیش از طراحی نشان می‌دهد چه پاک‌سازی‌ای لازم است. منبعی که برای کار روزانه خوب است شاید فیلدهایی را که خودش لازم ندارد ناقص نگه دارد. هرچه زودتر این را بفهمید، انتظار sponsor و برنامه‌ی زمانی واقعی‌تر می‌شود (pp. 450–451).

#### زیرسیستم ۲: change data capture

سازوکار CDC فقط چیزهایی را جدا می‌کند که از load قبل عوض شده‌اند. باید درج، ویرایش و حذف را بگیرد، تغییرهایی را که از راه غیرمعمول آمده‌اند هم ببیند، و دلیل تغییر و metadata آن را نگه دارد. بهتر است این کار پیش از انتقال حجیم داده انجام شود (pp. 451–452).

| روش | سود | محدودیت کتاب |
|---|---|---|
| Audit column | انتخاب ردیف تغییرکرده با timestamp | NULL و back-end script و delete می‌تواند تغییر را پنهان کند (p. 452) |
| Timed extract | سادگی‌ی انتخاب روز قبل | Restart تکرار و skip روز، از دست رفتن داده می‌سازد (p. 452) |
| Full diff | تضمین یافتن همه‌ی تغییر | Resource-intensive؛ compare نزدیک source یا CRC کمک می‌کند (pp. 452–453) |
| Log scraping/sniffing | خواندن transaction redo log | پیچیدگی و خطر خالی‌شدن log و از دست رفتن transaction (p. 453) |
| Message queue | Overhead کم با queue موجود | نبود replay و قطع connection داده را گم می‌کند (p. 453) |

#### زیرسیستم ۳: extract system

منبع می‌تواند mainframe، دیتابیس relational، فایل، XML، web log یا ERP باشد و تبدیل encoding و نوع رکورد و زبان خاص بخواهد. دو روش اصلی هست (pp. 453–454):

- **انتقال با فایل:** اجرای دوباره را بدون فشار به منبع ممکن می‌کند و فشرده‌سازی و رمزنگاری و شمردن ردیف‌ها آسان‌تر است.
- **انتقال با stream:** جریان یکپارچه‌تری دارد.

قالب XML self-describing است، ولی برای انتقال بزرگ و مکرر payload ممکن است کمتر از ۱۰٪ فایل باشد. Compression پیش از encryption انجام می‌شود چون فایل encrypted خوب فشرده نمی‌شود. داده‌ی بزرگ نیمه‌ساخت‌یافته می‌تواند با MapReduce/Hadoop به fact قابل‌load تبدیل شود، نه blob بی‌تفسیر (pp. 454–455).

### بررسی Cleaning و conforming داده

اینجا ETL ارزش افزوده ایجاد و metadata برای تشخیص علت source می‌سازد. Extract و delivery داده را حرکت می‌دهند؛ clean و conform کیفیت و معنای مشترک می‌سازند (p. 455).

#### بهبود فرهنگ و فرایند کیفیت داده

محدودیت فرم ورودی به‌تنهایی ممکن است کاربر را به ساختن مقدار ظاهراً معتبر وادارد. کتاب مسئله‌ی کوچک کیفیت را نشانه‌ی process شکسته می‌داند: باید commitment مدیریتی، reengineering، بهبود data entry و integration، آگاهی سرتاسری، همکاری و سنجش مستمر کنار هم باشند (pp. 455–456).

#### زیرسیستم ۴: data cleansing

پاک‌سازی باید تصحیح و حفظ تصویر واقعی source را متوازن و diagnosis زودهنگام و requirement بهبود source و معیار کیفیت در زمان و confidence روی خروجی بسازد. Profiling نقطه‌ی شروع حداقلی است (pp. 456–457).

هر quality screen مثل یک فیلتر تشخیصی است. سه نوع دارد: column screen که null و بازه و قالب را می‌آزماید، structure screen که سلسله‌مراتب و رابطه‌ی PK و FK و نشانی را می‌سنجد، و business rule screen که قاعده‌ی زمانی یا آستانه‌ی جمع را بررسی می‌کند. هر شکست یک error event می‌سازد و بعد سه راه دارید: کار را نگه دارید، ردیف را کنار بگذارید، یا آن را برچسب بزنید و عبور دهید. راه سوم بیشتر وقت‌ها بهتر است، چون ردیف کنارگذاشته‌شده سرنوشتش معلوم نیست و دیتابیس ناقص می‌ماند (pp. 457–458).

#### زیرسیستم ۵: error event schema

![Schema رویداد خطا با fact اصلی و fact جزئیات و date و batch و screen](../figures/19-01.png)

*Figure 19-1 (p. 459): grain fact اصلی هر خطای ایجادشده توسط quality screen است و detail هر field مشارکت‌کننده را نگه می‌دارد.*

جدول اصلی خطا کلید تاریخ و batch و screen را همراه timestamp و شدت خطا دارد. خود screen توصیف می‌کند چه معیاری آزموده شده، در کدام بخش، و هنگام خطا چه کار می‌شود. جدول جزئیات با کلید همان رویداد، چند فیلد و رکورد و شرط را به یک خطای پیچیده وصل می‌کند. هر screen خودش باید همان لحظه‌ی خطا این جدول‌ها را پر کند (pp. 458–460).

#### زیرسیستم ۶: audit dimension assembler

جدول audit شرایط ساخت هر ردیف fact را به داده تبدیل می‌کند: نمره‌ی کیفیت، flagها، نسخه‌ی ETL و نسخه‌ی قاعده‌ی تخصیص. اگر اجرا بی‌خطا باشد، همه‌ی ردیف‌های آن batch به یک ردیف audit وصل می‌شوند. اگر گروهی از ردیف‌ها خطا داشته باشند، ردیف audit جدا می‌گیرند (p. 460).

#### زیرسیستم ۷: deduplication

تطبیق رکوردها گاهی با یک کلید قطعی ممکن است و گاهی با شباهت تقریبی نام و نشانی. بعد قاعده‌ی survivorship از میان منبع‌های تطبیق‌خورده بهترین مقدار هر ستون را برمی‌دارد و یک ردیف conformed می‌سازد. کلید طبیعی همه‌ی منبع‌ها را نگه دارید تا بتوانید رد این ردیف را بگیرید (pp. 460–461).

#### زیرسیستم ۸: conforming

مرحله‌ی conforming، مقدار و محتوای ستون‌های مشابه را یکی می‌کند، ساختار را استاندارد می‌کند و تکراری‌ها را برمی‌دارد. لازم نیست همه‌چیز یک‌جا یکی شود: حتی یک ویژگی مشترک با نام و محتوای یکسان، مثل Customer Category، drill across را ممکن می‌کند و بعد می‌توانید شهر و استان و کشور را اضافه کنید (pp. 461–463).

### بررسی Delivery و آماده‌سازی برای presentation

مرحله‌ی delivery، داده‌ی پاک و conformed را به dimension و fact نهایی تبدیل می‌کند. dimension کوچک‌تر است، ولی کاربر از همان‌جا به همه‌ی اندازه‌ها می‌رسد. دادن surrogate، تبدیل کد به متن و تخت کردن سلسله‌مراتب در همین مرحله انجام می‌شود (p. 463).

#### زیرسیستم ۹: SCD manager

![جریان مقایسه‌ی source و انتخاب type 1 یا 2 یا 3 و نگاشت کلید جاری](../figures/19-04.png)

*Figure 19-4 (p. 464): مقایسه‌ی CRC و cross reference، insert و ignore و update و surrogate key map را هدایت می‌کند.*

نوع ۱ مقدار را overwrite و برای correction در تمام نسخه‌های type 2 همان entity اعمال می‌کند؛ staging و aggregate متأثر نیز باید به‌روز شوند. Type 2 ردیف با surrogate تازه و start/end و current flag می‌سازد و map جاری را به‌روز می‌کند. Type 3 مقدار قبلی را در attribute تازه و مقدار جدید را در ستون اصلی می‌گذارد و مانند type 1 aggregate متأثر را باطل می‌کند (pp. 464–467).

چهار نوع بعدی این‌طور فرق دارند (pp. 467–469):

- **نوع ۴:** یک mini-dimension مستقل که کلیدش در fact است.
- **نوع ۵:** همان نوع ۴، به‌علاوه‌ی یک outrigger نوع ۱ در dimension پایه که به mini-dimension جاری اشاره می‌کند.
- **نوع ۶:** ردیف نوع ۲ که مقدار جاری را هم به‌شکل نوع ۱ کنار مقدار تاریخی دارد.
- **نوع ۷:** علاوه بر surrogate تاریخی، کلید durable هم در fact هست؛ وصل کردن آن به ردیف جاری نمای نوع ۱ را می‌دهد.

#### زیرسیستم ۱۰: surrogate key generator

سازنده‌ی surrogate برای هر dimension کلیدی می‌سازد که معنا ندارد، به یک نمونه‌ی دیتابیس وابسته نیست و با چند کلاینت هم‌زمان کار می‌کند. گرفتن شماره از sequence یا از خود ابزار ETL بهتر از trigger دیتابیس است که می‌تواند گلوگاه سرعت شود. چسباندن کلید operational به timestamp نه مقیاس می‌گیرد و نه قابل‌اعتماد است (pp. 469–470).

#### زیرسیستم ۱۱: hierarchy manager

چند سلسله‌مراتب می‌توانند کنار هم ستون‌های یک dimension تخت باشند، به شرطی که هرکدام در سطح grain فقط یک مقدار داشته باشند. سلسله‌مراتب با عمق ثابت در ستون می‌نشیند و سلسله‌مراتب ragged عمیق، مثل سازمان، در bridge. نگه داشتن نسخه‌ی normalized در staging برای راحتی نگهداری اشکالی ندارد، ولی snowflake در presentation توصیه نمی‌شود (p. 470).

#### زیرسیستم ۱۲: special dimensions manager

چند dimension خاص منبع معمولی ندارند (pp. 470–472):

- **جدول تاریخ:** با تقویم مالی یا فرهنگی ساخته می‌شود.
- **جدول junk:** همه‌ی ترکیب‌ها را از پیش می‌سازید یا هر ترکیب را وقتی دیده شد اضافه می‌کنید.
- **جدول mini-dimension:** از دل dimension ورودی بیرون می‌آید.
- **جدول shrunken conformed:** از dimension پایه ساخته می‌شود، ولی کلید مستقل می‌خواهد تا بازنشسته شدن کلید یک ردیف پایه مشکل نسازد.

جدول‌های lookup کوچک و ثابت را خود ETL می‌سازد. dimensionی که کاربر نگه می‌دارد باید در کسب‌وکار مالک داشته باشد و یک رابط برای ویرایش. به هر ردیف تخصیص‌نیافته یک برچسب یکتا بدهید، مثل Not Yet Assigned 157؛ آن‌وقت این ردیف‌ها در گزارش روی هم جمع نمی‌شوند و معلوم است کدام را باید اصلاح کرد (pp. 472–473).

#### زیرسیستم ۱۳: fact table builder

کار loader نوع transaction این است که هر رویداد و اندازه‌ی همان لحظه را با bulk insert، partition و کلید audit یا restart بنویسد. loader نوع periodic مقدار هر دوره‌ی منظم را می‌نویسد. نوع hot rolling آن ماه جاری را هر روز با مانده‌ی روز قبل به‌روز می‌کند، اگر قاعده‌ی پایان دوره را داشته باشید (pp. 473–474).

جدول accumulating snapshot وضعیت فعلی فرایندی را نشان می‌دهد که آغاز و پایان روشنی دارد؛ با رسیدن هر milestone ردیفش به‌روز می‌شود. fact نوع transaction جزئیات و نوع periodic وضعیت‌های گذشته را کنارش می‌گذارد. اگر فرایند زیاد دور می‌زند یا از مسیر بیرون می‌رود، این نوع جدول مناسب نیست (p. 475).

#### زیرسیستم ۱۴: surrogate key pipeline

![جایگزینی natural key در fact با surrogate key چهار dimension و بازگرداندن خطا](../figures/19-11.png)

*Figure 19-11 (p. 476): referential integrity failure و key collision قبل و هنگام load به فرایند مسئول بازگردانده می‌شوند.*

هر dimension پیش از fact به‌روز می‌شود، و بعد natural key با surrogate درست همان زمان عوض می‌شود. برای داده‌ی تاریخی یا fact دیررسیده، تاریخ تراکنش باید میان شروع و پایان اثر ردیف dimension باشد؛ وگرنه همه‌ی گذشته به نسخه‌ی جاری می‌چسبد. اگر ردیفی پیدا نشد، نگذارید inner join آن فروش را بی‌صدا حذف کند (pp. 475–477).

#### زیرسیستم ۱۵: multivalued dimension bridge builder

مرحله‌ی ETL، مجموعه‌ی مشاهده‌شده را به group منحصربه‌فرد یا group قابل‌بازاستفاده تبدیل می‌کند؛ انتخاب ساده و universal نیست. اگر member دارای type 2 باشد bridge نیز time-varying می‌شود. Weighting factor در صورت مبنای منطقی allocation می‌سازد وگرنه نباید ساختگی باشد (pp. 477–478).

#### زیرسیستم ۱۶: late arriving data handler

داده‌ی late سه حالت دارد (pp. 478–479):

- **رسیدن دیر fact:** کلید همان زمان لازم است؛ شاید مانده‌های بعدی را هم باید اصلاح کنید و به مسئول compliance خبر دهید.
- **رسیدن دیر تغییر نوع ۲:** شاید باید تاریخ اثر و کلید ردیف‌های بعدی را اصلاح کنید.
- **مشتری معتبری که هنوز نرسیده:** یک ردیف dimension با surrogate تازه و ویژگی‌های موقت بسازید و بعد با نوع ۱ کاملش کنید تا کلید fact عوض نشود. یک دوره‌ی کوتاه که داده موقت است، اجتناب‌ناپذیر است.

#### زیرسیستم ۱۷: dimension manager

مدیر dimension تنها منبع conformed dimension است. برچسب‌های توافق‌شده، کلیدها، نوع‌های ۱ و ۲ و ۳، شماره‌ی نسخه و انتشار هم‌زمان برای همه‌ی تأمین‌کننده‌های fact با اوست. شماره‌ی نسخه روی همه‌ی ردیف‌ها کمک می‌کند drill across از یک release استفاده کند، به‌ویژه وقتی محیط توزیع‌شده است (pp. 479–480).

#### زیرسیستم ۱۸: fact provider

تأمین‌کننده‌ی fact، dimension منتشرشده را می‌گیرد، fact را با کلید درست load می‌کند و اصلاح‌ها و تغییرهای دیررسیده را اعمال می‌کند. aggregate نامعتبر را برمی‌دارد و دوباره می‌سازد، داده‌ی پایه و aggregate را می‌آزماید و بعد آن‌ها را آنلاین می‌کند. کاربر باید بداند چه چیزی به‌روز شده، نسخه‌ی dimension چیست، کدام رکورد دیر رسیده و کدام جمع تاریخی عوض شده است (pp. 480–481).

#### زیرسیستم ۱۹: aggregate builder

ساختارهای aggregate برای سرعت‌اند و باید همیشه با داده‌ی اتمی پایه بخوانند. به‌روزرسانی افزایشی سریع‌تر است، ولی اگر dimension تغییر مهمی کند باید aggregate را از نو بسازید؛ تا وقتی با پایه نمی‌خواند، آفلاینش کنید. برای طراحی، log کوئری‌های کند را ببینید؛ حتی کوئری‌هایی که کاربر از کندی رهایشان کرده است (p. 481).

#### زیرسیستم ۲۰: OLAP cube builder

ابزار OLAP ادامه‌ی star در دیتابیس relational است، نه رقیب آن؛ بهترین منبع cube همان schema dimensional است. سلسله‌مراتب باید پیش از load سالم باشد. نوع ۲ یک عضو تازه می‌سازد و مشکلی ندارد، ولی نوع ۱ که تاریخ را بازنویسی می‌کند ممکن است cube را به پردازش دوباره، خرابی یا ساختن از نو بکشاند (pp. 481–482).

#### زیرسیستم ۲۱: data propagation manager

رساندن داده از presentation به شریک، نهاد ناظر، نرم‌افزار تحلیلی آماده یا ابزار data mining هم ETL است. یک فرق دارد: قالب مقصد دست شما نیست و خروجی باید دقیقاً با مشخصات طرف مقابل بخواند (p. 482).

### مدیریت محیط ETL

موفقیت عملیاتی سه معیار reliability و availability و manageability دارد. Model و BI خوب بدون load به‌موقع و سازگار و قابل‌تکامل منبع قابل‌اعتماد تصمیم نمی‌شود (p. 483).

#### زیرسیستم ۲۲: job scheduler

زمان‌بند metadata-driven فقط به ساعت نگاه نمی‌کند: وابستگی‌ها، آماده بودن فایل و جدول، رویداد real-time و پیشرفت کار را هم می‌سنجد. به تعریف job، زمان‌بندی با ساعت یا رویداد، ثبت metadata، log در دیتابیس و اعلان نیاز دارید. اگر ساختن dimension مشتری شکست بخورد، fact فروش که به آن وابسته است باید متوقف شود (pp. 483–485).

#### زیرسیستم ۲۳: backup system

نسخه‌ی backup، staging لازم برای شروع دوباره و archive قابل‌بازیابی باید در زمان مجاز جا شوند، مسئول داشته باشند و خودکار اجرا شوند. افزونگی سخت‌افزار جلوی حذف اشتباه به دست آدم را نمی‌گیرد. archive میان هزینه و نیاز به تاریخ و compliance تعادل می‌خواهد و باید سال‌ها بعد، بدون نرم‌افزار منسوخ، خوانا بماند (pp. 485–486).

#### زیرسیستم ۲۴: recovery و restart

خرابی شبکه، دیتابیس، دیسک، حافظه، کیفیت داده و حتی upgrade غافلگیرکننده را از پیش ببینید. commitهای کوچک، checkpoint، staging، و زمان load یا surrogate روی fact کمک می‌کنند کار را ادامه دهید یا به عقب برگردانید. گاهی شروع از اول امن‌تر از نجات یک load نیمه‌کاره است؛ و هرچه فرایند تکه‌تکه‌تر باشد، بازیابی کم‌دردسرتر است (pp. 486–488).

#### زیرسیستم ۲۵: version control

کنترل نسخه از همه‌ی منطق و metadata یک snapshot کامل نگه می‌دارد، با برداشتن و برگرداندن فایل، نمایش تفاوت و یک شماره‌ی release اصلی. برای compliance، خود نرم‌افزار آن زمان هم باید همراه archive قابل‌بازیابی باشد تا بتوانید تبدیل قدیمی را دوباره اجرا کنید (p. 488).

#### زیرسیستم ۲۶: version migration

انتقال یعنی بردن یک نسخه‌ی کامل از development به test و بعد به production، با امکان rollback و اتصال‌هایی که یک‌جا تعریف شده‌اند. محیط test باید شبیه production باشد و ساختن schema و index و aggregate، backup و restore و راه‌اندازی BI همه با اسکریپت انجام و آزموده شود. تغییر مستقیم در production این زنجیره را می‌شکند (p. 488).

#### زیرسیستم ۲۷: workflow monitor

ابزار monitoring از زمان‌بند می‌گیرد کدام کار در انتظار، در حال اجرا، تمام‌شده یا متوقف است، چند ردیف و چه خطایی داشته و روندش چه بوده است. زمان اجرای غیرعادی، چه کوتاه و چه بلند، باید هشدار بدهد. CPU، حافظه، دیسک، buffer، دیتابیس و سرور را هم ثبت کنید تا گلوگاه پیدا شود (p. 489).

فهرست گلوگاه‌های کتاب بلند است: index بد، انتخاب بد optimizer، کمبود RAM، مرتب‌سازی، تبدیل کند، I/O، خواندن و نوشتن اضافه، ساختن aggregate از نو، CDC دیرهنگام، نبود اجرای موازی، logging و شبکه. مانیتورینگ باید بگوید گلوگاه کجاست، نه فقط این‌که کار کند است (pp. 489–490).

#### زیرسیستم ۲۸: sorting system

مرتب‌سازی برای aggregation، join فایل‌ها و پیدا کردن مشکل کیفیت لازم می‌شود. ابزار ETL، DBMS یا یک برنامه‌ی جدای مرتب‌سازی می‌تواند انجامش دهد؛ این آخری می‌تواند هم‌زمان چند خروجی و جمع‌های سطحی هم بسازد. آن را انتخاب کنید که در زیرساخت واقعی شما کارآمدتر است (p. 490).

#### زیرسیستم ۲۹: lineage و dependency analyzer

دو مفهوم را از هم جدا کنید. lineage از فیلد نهایی به عقب می‌رود و نشان می‌دهد از کدام منبع و تبدیل آمده است؛ برای اثبات پردازش و compliance. dependency از منبع به جلو می‌رود و جدول‌ها و گزارش‌های وابسته را نشان می‌دهد؛ برای این‌که ببینید تغییر منبع به چه چیزی می‌خورد (pp. 490–491).

#### زیرسیستم ۳۰: problem escalation

اجرا باید بدون دخالت آدم و با اعلان خودکار باشد. پشتیبانی از help desk شروع می‌شود، به مدیر سیستم یا DBA و بعد به مدیر و توسعه‌دهنده‌ی ETL می‌رسد. هر اعلان را با نوع، وضعیت و راه‌حلش در دیتابیس ثبت کنید تا فقط یک پیام گذرا نباشد (pp. 491–492).

#### زیرسیستم ۳۱: parallelizing و pipelining

اجرای موازی برای تحویل در processing window از چند processor یا grid استفاده می‌کند و ترجیحاً خودکار است. Extract با partition منطقی و transformation موازی انجام می‌شود؛ flow دستی با افزودن processor باید بازطراحی نشود و source نباید process متضاد بسازد (p. 492).

#### زیرسیستم ۳۲: security system

دسترسی به داده و metadata باید role-based باشد و سابقه‌ی دسترسی و تغییر هر ماژول ثبت شود. انتقال داده حتی پشت firewall باید امن باشد، دسترسی مدیر production کنترل شود و رسانه‌ی backup محافظت شود. خود تیم ETL هم بخشی از threat model است (pp. 492–493).

#### زیرسیستم ۳۳: compliance manager

زنجیره‌ی نگه‌داری داده، محتوا و وضعیت داده در هر زمان و دسترسی مجاز را حفظ می‌کند. در محدودیت شدید، type 1 و type 3 overwrite ممنوع و همه‌ی change به insert با begin/end تبدیل می‌شود. این الگو نباید بدون دستور روشن compliance officer بر همه‌ی داده تحمیل شود (pp. 493–495).

![Fact تراکنش سازگار با compliance با نسخه‌ی زمانی و منبع و علت تغییر](../figures/19-12.png)

*Figure 19-12 (p. 494): نسخه‌ی تازه با همان fact surrogate key و begin/end version، تاریخ overwrite را حفظ می‌کند.*

سازوکار compliance یک چیز جدا نیست؛ از کنار هم آمدن lineage، dependency، کنترل نسخه، backup و restore، امنیت و جدول audit ساخته می‌شود. اگر hash داده نزد یک طرف سوم مورد اعتماد بماند، می‌توانید اصالت archive را بیازمایید. جدول‌های پس‌زمینه‌ی این کار می‌توانند از BI روزمره جدا باشند (pp. 494–495).

#### زیرسیستم ۳۴: metadata repository manager

هر سه نوع metadata، یعنی process و technical و business، باید با تعادل میان هیچ و افراط جمع و مدیریت شود. زمان capture در development و مالک metadata manager مشخص لازم است؛ metadata حاصل کار سی و سه زیرسیستم دیگر را قابل‌استفاده نگه می‌دارد (pp. 495–496).

### جمع‌بندی

سیستم ETL معماری گسترده‌ای از extract و quality و conformity و delivery و operation است، نه صرفاً سه مرحله. فهم کل requirement و سپس قرار دادن architecture مؤثر، مقدمه‌ی فرایند ساخت فصل ۲۰ است (p. 496).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Full diff برای CDC | همه‌ی تغییر حتی delete قابل‌کشف | منابع مقایسه‌ی کامل زیاد (pp. 452–453) |
| Extract به file | Restart و encryption و verification آسان | مرحله‌ی بیشتر نسبت به stream (pp. 453–455) |
| Tag خطا و عبور ردیف | Pipeline کامل و خطا قابل‌ردیابی | مصرف‌کننده باید confidence را ببیند (p. 458) |
| Suspense file | جداسازی ردیف مشکل‌دار | ردیف نامعلوم و database موقتاً ناقص (p. 458) |
| Batch با latency بیشتر | پردازش و کیفیت ساده‌تر | تازگی کمتر (p. 447) |
| Microbatch یا streaming | Latency بسیار کم | تغییر پارادایم و پیاده‌سازی مجدد pipeline (p. 447) |
| Accumulating update | وضعیت جاری process مستقیم | تاریخ میانی و عملیات update سنگین (p. 475) |
| Compliance append-only | Chain of custody کامل | نسخه و storage و زمینه‌ی بیشتر (pp. 493–495) |

## فراتر از کتاب

- از نظر vault فهرست ۳۴تایی را باید به‌عنوان capability map خواند، نه checklist ابزار. یک scheduler یا یک warehouse می‌تواند چند capability را هم‌زمان تأمین کند، ولی نام داشتن ابزار ثابت نمی‌کند restart و lineage و escalation واقعاً طراحی و آزموده شده‌اند.
- درباره‌ی Error event schema شکاف میان pipeline health و data health را کم می‌کند: تعداد ردیف و مدت job وضعیت اجرا و error event معنای خرابی داده را نشان می‌دهد. اتصال این دو، incident را از «job سبز، عدد غلط» به مسیری قابل‌تحقیق تبدیل می‌کند.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۵](05-procurement.md) SCD، [فصل ۶](06-order-management.md) audit dimension، [فصل ۸](08-customer-relationship-management.md) deduplication و MDM، [فصل ۹](09-human-resources-management.md) hierarchy bridge، [فصل ۱۸](18-dimensional-modeling-process-and-tasks.md) mapping و [فصل ۲۰](20-etl-system-design-and-development-process-and-tasks.md) پیاده‌سازی این capabilityها را تکمیل می‌کنند.

> **In practice:** در reference stack، dlt cursor روی update_date برای CDC است، اما hard delete در source دیده نمی‌شود؛ این شکاف باید با reconciliation یا روش مکمل مدیریت شود. Bronze خام و Silver پاک‌سازی‌شده و Gold ابعادی، نقش extract و clean/conform و deliver را دارند. در dbt ترتیب ساخت از `ref()` می‌آید و staging viewها تنها جای deduplication‌اند؛ Airflow و loader مسئول retry و checkpoint‌اند. تاریخ SCD فقط برای جدول‌های append-only می‌ماند. GitLab CI version و migration، Authentik role و Prometheus/OpenTelemetry/Grafana monitor و escalation را پوشش می‌دهند. Errorهای freshness و volume و uniqueness و reconciliation و schema drift باید در شکلی قابل تحلیل ثبت شوند، نه فقط در log زودگذر.
>
> **Your turn:** Loader ساعتی با update_date اجرا می‌شود و ردیفی در source حذف شده، ولی همه‌ی runها موفق‌اند. چرا CDC کامل نیست؟
>
> *Answer:* Cursor فقط ردیف موجود با update_date جدید را می‌بیند و حذف فیزیکی ردیف قدیمی سیگنالی ندارد؛ CDC باید deletion را نیز capture یا با full diff و reconciliation جدا آشکار کند (pp. 451–453).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چهار ناحیه‌ی ۳۴ زیرسیستم و شماره‌هایشان چیست؟**

   *Answer:* Extracting زیرسیستم ۱ تا ۳، cleaning/conforming چهار تا ۸، delivering نه تا ۲۱ و managing بیست‌ودو تا ۳۴ (pp. 449–450).

2. **چرا timed extract صرفاً بر اساس دیروز برای restart مطمئن نیست؟**
   - [ ] چون ساعت سرور منبع معمولاً با ساعت ETL یکی نیست
   - [x] چون با اجرای نشده یا تکراری، داده جا می‌افتد یا دو بار می‌آید
   - [ ] چون خواندن یک روز کامل از منبع هر شب کندتر از CDC است

   *Answer:* انتخاب زمانی بدون checkpoint وضعیت اجرا را نمی‌داند و duplicate یا missed data می‌سازد (p. 452).

3. **سطح grain در error event fact و detail fact چیست؟**

   *Answer:* یک ردیف برای هر error ایجادشده توسط screen و در detail یک ردیف برای هر field مشارکت‌کننده در record مشخص؛ یک error پیچیده چند detail دارد (pp. 458–460).

4. **چرا در surrogate key pipeline برای late fact نباید همیشه current key گرفت؟**

   *Answer:* Key باید با transaction date و effective start/end ردیف dimension تاریخی مطابقت داشته باشد تا context زمان واقعی رویداد حفظ شود (pp. 476–477).

5. **وقتی ردیف dimension مشتری دیر می‌رسد، چگونه بدون تغییر fact key حل می‌شود؟**

   *Answer:* Surrogate تازه و ردیف dimension با attribute موقت ساخته و بعداً همان ردیف با type 1 کامل می‌شود؛ fact از ابتدا به همین key وصل است (p. 479).

6. **دو مفهوم lineage و dependency چه جهت متفاوتی دارند؟**

   *Answer:* Lineage از خروجی به source و transform upstream و dependency از source به خروجی و impact downstream می‌رود (pp. 490–491).

7. **بعضی شب‌ها فروش مشتری تازه با کلید «ناشناس» ثبت می‌شود، چون job فروش زودتر از job مشتری تمام می‌شود. ترتیب درست و دلیلش؟**

   *Answer:* اول dimension و بعد fact، تا کلید طبیعی هر فروش با ردیف معتبر همان زمان عوض شود (pp. 475–477). برای مشتری‌ای که واقعاً دیر می‌رسد هم مسیر late arriving جدا بگذارید (pp. 463–482).
