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

- **یادآوری:** **Requirement پیش از ساختار ETL می‌آید**: business و compliance و quality و security و integration و latency و archive و BI interface و skill و license هر یک می‌توانند show-stopper باشند (pp. 444–449).
- **یادآوری:** **Extract فقط خواندن source نیست**: profiling برای go/no go، CDC برای همه‌ی insert و edit و delete و extract برای انتقال قابل‌تکرار و امن لازم است (pp. 450–455).
- **یادآوری:** **Quality screen تشخیص و اقدام دارد**: column و structure و business rule خطا را می‌یابند و halt یا suspend یا tag را انتخاب می‌کنند؛ error event schema همه را ثبت می‌کند (pp. 456–460).
- **یادآوری:** **Delivery قراردادهای مدل را اجرا می‌کند**: SCD و surrogate key و hierarchy و bridge و late arriving data و aggregate و OLAP و propagation زیرسیستم مستقل دارند (pp. 463–482).
- **یادآوری:** **Dimension پیش از fact به‌روز می‌شود**: natural key ورودی با key معتبر در زمان رویداد جایگزین می‌شود تا referential integrity حفظ شود (pp. 475–477).
- **یادآوری:** **Production ETL باید قابل‌اتکا و قابل‌بازیابی باشد**: scheduler و backup و restart و version control و monitoring و security و compliance و metadata شرط reliability و availability و manageability‌اند (pp. 483–496).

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

در این بخش، ETL سهم نامتناسبی از زمان DW/BI را می‌گیرد، چون requirement و source و budget و window و skill هم‌زمان فشار می‌آورند. پاسخ «بستگی دارد» نباید به spaghetti از table و script و trigger و schedule تبدیل شود. ۳۴ subsystem فهرست مشترک برای طراحی ساختاریافته‌اند، نه دستور خرید ۳۴ محصول (pp. 443–444).

### جمع‌آوری requirementها

پیش از design باید برای ده حوزه پاسخ کوتاه داشت. بیشتر requirementها constraint هستند؛ آزادی طراح درون این مرزها معنا دارد و هر حوزه می‌تواند پروژه را متوقف کند (p. 444).

#### نیاز business

در این بخش، KPI هدف و drill-down و drill-across لازم برای فهم چرایی تغییر فهرست می‌شود. Business need منبع و transformation را هدایت می‌کند؛ ETL بدون این فهرست فقط داده جابه‌جا می‌کند (p. 444).

#### Compliance

داده و report مشمول محدودیت و input و transformation لازم برای chain of custody مشخص می‌شود. Copy آنلاین و آفلاین، archive و usable lifetime و اثبات صحت و کامل‌بودن و عدم دست‌کاری با legal یا compliance officer و BI team تعیین می‌شود (p. 445).

#### کیفیت داده

در این بخش، Element با کیفیت غیرقابل‌قبول و توافق اصلاح در source فهرست می‌شود. یافته‌ی profiling که باید مداوم monitor و flag شود نیز مشخص می‌گردد؛ کیفیت به‌سبب توزیع source و نیاز integration و compliance مسئله‌ی مدیریتی است (p. 445).

#### Security

در این بخش، Warehouse انتشار گسترده و security نیاز need-to-know دارد. داده‌ی حساس و privacy با مدیریت ارشد و security manager روشن می‌شود. Backup media همان‌قدر مهم است که online password؛ برداشتن media می‌تواند همان نفوذ را کامل کند (p. 446).

#### یکپارچه‌سازی داده

در این بخش، Conformed dimension attribute و domain مشترک برای drill across و conformed fact تعریف مشترک KPI برای difference و ratio می‌سازد. Bus matrix اولویت integration و تعهد executive و ETL owner هر process را نشان می‌دهد؛ MDM نیز لزوماً همه‌ی operational system را پوشش نمی‌دهد (pp. 446–447).

#### Data latency

در این بخش، Latency سرعت رسیدن source به user است و architecture را تعیین می‌کند. Batch با الگوریتم و parallelism سریع‌تر می‌شود، ولی نیاز بسیار فوری تغییر پارادایم به microbatch یا streaming است و تقریباً همه‌ی pipeline را بازپیاده‌سازی می‌کند. Demand روزانه تا آنی و trade-off کیفیت باید صریح باشد (p. 447).

#### بررسی Archive و lineage

کتاب staging پس از extract و clean/conform و deliver را پیشنهاد می‌کند. Staged data مگر با تصمیم آگاهانه archive می‌شود، چون بازیابی از media معمولاً ساده‌تر از بازسازی extract و algorithm قدیمی است. Origin و processing step و retention و constraint همراه archive ثبت می‌شود (pp. 447–448).

#### بررسی Interface تحویل BI

در این بخش، ETL و modeler مسئول content و structure ساده و سریع برای BI هستند؛ تحویل normalized physical model و ترک کار خطاست. Fact و dimension exposed و cube و structure خاص و index و aggregate توافق‌شده فهرست می‌شود (p. 448).

#### مهارت موجود

طراحی به OS و ETL tool و script و language و SQL و DBMS و OLAP skill واقعی تیم وابسته است. Hand code در برابر package علاوه بر license، تبعات بلندمدت پشتیبانی دارد و نباید بر توانایی نامأنوس تیم سوار شود (pp. 448–449).

#### Legacy license

در این بخش، License موجود ممکن است مزیت محیطی یا محدودیت غلط باشد. باید روشن شود استفاده exclusive الزام است یا توصیه؛ چالش آن با مدیریت نیازمند مورد مستند و پذیرش تصمیم نهایی است (p. 449).

### سی و چهار زیرسیستم ETL

چهار ناحیه، مسیر کامل را می‌سازند: subsystem ۱ تا ۳ extracting، ۴ تا ۸ cleaning/conforming، ۹ تا ۲۱ delivering و ۲۲ تا ۳۴ managing. فصل ۱۹ همه را معرفی و فصل ۲۰ انتخاب و پیاده‌سازی متناسب هر وضعیت را شرح می‌دهد (pp. 449–450).

### استخراج و ورود داده به warehouse

این ناحیه source را می‌فهمد و داده را به محیطی می‌آورد که ETL مستقل از operational system روی آن کار کند (p. 450).

#### زیرسیستم ۱: data profiling

در این بخش، Profiling محتوا و consistency و structure را با تحلیل واقعی توصیف می‌کند. نقش strategic آن go/no go زودهنگام source و نقش tactical آن کشف مشکل پیش از design و تعیین ماشین‌آلات cleaning است. Source مناسب production ممکن است field غیرضروری برای عملیات را ناقص نگه دارد؛ profiling زودهنگام انتظار sponsor و schedule را واقعی می‌کند (pp. 450–451).

#### زیرسیستم ۲: change data capture

در این بخش، CDC فقط تغییر از load قبلی را جدا می‌کند و باید insertion و edit و deletion و مسیر nonstandard و reason code و metadata را پوشش دهد. انجام آن پیش از bulk transfer ترجیح دارد (pp. 451–452).

| روش | سود | محدودیت کتاب |
|---|---|---|
| Audit column | انتخاب ردیف تغییرکرده با timestamp | NULL و back-end script و delete می‌تواند تغییر را پنهان کند (p. 452) |
| Timed extract | سادگی‌ی انتخاب روز قبل | Restart تکرار و skip روز، از دست رفتن داده می‌سازد (p. 452) |
| Full diff | تضمین یافتن همه‌ی تغییر | Resource-intensive؛ compare نزدیک source یا CRC کمک می‌کند (pp. 452–453) |
| Log scraping/sniffing | خواندن transaction redo log | پیچیدگی و خطر خالی‌شدن log و از دست رفتن transaction (p. 453) |
| Message queue | Overhead کم با queue موجود | نبود replay و قطع connection داده را گم می‌کند (p. 453) |

#### زیرسیستم ۳: extract system

در این بخش، Source می‌تواند mainframe و relational و file و XML و web log و ERP باشد و تبدیل encoding و record type و زبان خاص بخواهد. File و stream دو روش اصلی‌اند. File restart و rerun بدون فشار source و compression/encryption و count verification را آسان‌تر می‌کند؛ stream جریان یکپارچه‌تر است (pp. 453–454).

در این بخش، XML self-describing است، ولی برای انتقال بزرگ و مکرر payload ممکن است کمتر از ۱۰٪ فایل باشد. Compression پیش از encryption انجام می‌شود چون فایل encrypted خوب فشرده نمی‌شود. داده‌ی بزرگ نیمه‌ساخت‌یافته می‌تواند با MapReduce/Hadoop به fact قابل‌load تبدیل شود، نه blob بی‌تفسیر (pp. 454–455).

### بررسی Cleaning و conforming داده

اینجا ETL ارزش افزوده ایجاد و metadata برای تشخیص علت source می‌سازد. Extract و delivery داده را حرکت می‌دهند؛ clean و conform کیفیت و معنای مشترک می‌سازند (p. 455).

#### بهبود فرهنگ و فرایند کیفیت داده

در این بخش، Constraint فرم ورودی به‌تنهایی ممکن است کاربر را به ساختن مقدار ظاهراً معتبر وادارد. کتاب مسئله‌ی کوچک کیفیت را نشانه‌ی process شکسته می‌داند: باید commitment مدیریتی، reengineering، بهبود data entry و integration، آگاهی سرتاسری، همکاری و سنجش مستمر کنار هم باشند (pp. 455–456).

#### زیرسیستم ۴: data cleansing

در این بخش، Cleansing باید تصحیح و حفظ تصویر واقعی source را متوازن و diagnosis زودهنگام و requirement بهبود source و معیار کیفیت در زمان و confidence روی خروجی بسازد. Profiling نقطه‌ی شروع حداقلی است (pp. 456–457).

در این بخش، Quality screen مانند filter تشخیصی است. Column screen null و range و format، structure screen hierarchy و PK/FK و address و business rule screen قاعده‌ی زمانی یا aggregate threshold را آزمایش می‌کند. در failure، error event ثبت و halt یا suspension یا tag انتخاب می‌شود. Tag و عبور داده در بسیاری موارد بهتر است؛ suspension ردیف را نامعلوم و database ناقص نگه می‌دارد (pp. 457–458).

#### زیرسیستم ۵: error event schema

![Schema رویداد خطا با fact اصلی و fact جزئیات و date و batch و screen](../figures/19-01.png)

*Figure 19-1 (p. 459): grain fact اصلی هر خطای ایجادشده توسط quality screen است و detail هر field مشارکت‌کننده را نگه می‌دارد.*

در این بخش، Date و batch و screen و timestamp و severity در fact اصلی‌اند. Screen criterion و module و exception action را توصیف می‌کند. Detail با error event key چند field و record و condition را به یک خطای پیچیده وصل می‌کند؛ هر screen مسئول populate در لحظه‌ی خطا است (pp. 458–460).

#### زیرسیستم ۶: audit dimension assembler

در این بخش، Audit dimension metadata لحظه‌ی ساخت fact را به داده تبدیل می‌کند: quality rating و flag و ETL version و allocation version. Run کاملاً سالم یک ردیف audit برای همه‌ی factهای همان batch و خطای گروهی دیگر ردیف متمایز می‌سازد (p. 460).

#### زیرسیستم ۷: deduplication

در این بخش، Match ممکن است با key قطعی یا شباهت fuzzy نام و address باشد. Survivorship با business rule بهترین column از sourceهای matched را در یک conformed row نگه می‌دارد. Back reference یا natural key هر source مشارکت‌کننده باید باقی بماند تا ردیف یکپارچه قابل‌ردیابی باشد (pp. 460–461).

#### زیرسیستم ۸: conforming

در این بخش، Conforming domain و content ستون‌های dimension مشابه را هم‌راستا و ساختار را استاندارد و deduplicated می‌کند. حتی یک attribute مشترک با نام و محتوای یکسان، مانند Customer Category، شروع integration و drill across است و می‌توان به‌تدریج city و state و country را افزود (pp. 461–463).

### بررسی Delivery و آماده‌سازی برای presentation

در این بخش، Delivery خروجی clean و conformed را به dimension و fact نهایی تبدیل می‌کند. Dimension کوچک‌تر اما entry point تمام measurement است؛ surrogate assignment و decode و flatten در این ناحیه انجام می‌شود (p. 463).

#### زیرسیستم ۹: SCD manager

![جریان مقایسه‌ی source و انتخاب type 1 یا 2 یا 3 و نگاشت کلید جاری](../figures/19-04.png)

*Figure 19-4 (p. 464): مقایسه‌ی CRC و cross reference، insert و ignore و update و surrogate key map را هدایت می‌کند.*

در این بخش، Type 1 مقدار را overwrite و برای correction در تمام نسخه‌های type 2 همان entity اعمال می‌کند؛ staging و aggregate متأثر نیز باید به‌روز شوند. Type 2 ردیف با surrogate تازه و start/end و current flag می‌سازد و map جاری را به‌روز می‌کند. Type 3 مقدار قبلی را در attribute تازه و مقدار جدید را در ستون اصلی می‌گذارد و مانند type 1 aggregate متأثر را باطل می‌کند (pp. 464–467).

در این بخش، Type 4 mini-dimension مستقل با key در fact دارد. Type 5 علاوه بر آن، type 1 outrigger به mini-dimension جاری در base dimension می‌گذارد. Type 6 در ردیف type 2، attribute جاری type 1 را در کنار مقدار تاریخی نگه می‌دارد. Type 7 در fact علاوه بر surrogate key تاریخی، durable key ثابت دارد تا join به current row نمای type 1 بدهد (pp. 467–469).

#### زیرسیستم ۱۰: surrogate key generator

در این بخش، Generator برای هر dimension key بی‌معنا و مستقل از database instance و مناسب distributed client می‌سازد. Sequence مستقیم یا ETL generator از trigger پرکاربرد بهتر است؛ الحاق operational key و timestamp مقیاس‌پذیر و مطمئن نیست (pp. 469–470).

#### زیرسیستم ۱۱: hierarchy manager

چند hierarchy می‌توانند به‌صورت attribute در dimension flat کنار هم باشند، مشروط بر single-valued بودن در grain key. Fixed depth با ستون و ragged عمیق با bridge سازمان مدیریت می‌شود. Normalized staging برای maintenance مجاز است، ولی presentation snowflake توصیه نمی‌شود (p. 470).

#### زیرسیستم ۱۲: special dimensions manager

در این بخش، Date/time بدون source متعارف و با calendar مالی یا فرهنگی، junk با ترکیب از پیش یا on-the-fly، mini-dimension از input dimension و shrunken conformed dimension از base ساخته می‌شوند. Shrunken key مستقل می‌خواهد تا بازنشسته‌شدن key نمونه‌ی base مشکل نسازد (pp. 470–472).

در این بخش، Small static lookup را ETL می‌سازد. User-maintained dimension باید مالک business و interface maintenance داشته باشد؛ label یکتا مانند Not Yet Assigned 157 از تجمع ردیف‌های تخصیص‌نیافته در report جلوگیری و مسیر اصلاح را روشن می‌کند (pp. 472–473).

#### زیرسیستم ۱۳: fact table builder

در این بخش، Transaction loader رویداد لحظه‌ای و measure همان لحظه را با bulk insert و partition و audit/restart key می‌سازد. Periodic snapshot مقدار period منظم را load می‌کند و hot rolling snapshot ماه جاری را با balance روز قبل به‌روز می‌کند، اگر قاعده‌ی period-end در دسترس باشد (pp. 473–474).

در این بخش، Accumulating snapshot وضعیت جاری process با آغاز و پایان مشخص را با date milestone و update مکرر می‌سازد. Transaction جزئیات و periodic تاریخ مقطعی را مکمل آن می‌کند؛ loop و deviation زیاد استفاده از accumulating را دشوار می‌سازد (p. 475).

#### زیرسیستم ۱۴: surrogate key pipeline

![جایگزینی natural key در fact با surrogate key چهار dimension و بازگرداندن خطا](../figures/19-11.png)

*Figure 19-11 (p. 476): referential integrity failure و key collision قبل و هنگام load به فرایند مسئول بازگردانده می‌شوند.*

در این بخش، Dimension پیش از fact به‌روز می‌شود و natural key با key درست در historical context جایگزین می‌شود. برای history یا late fact، transaction date باید میان effective start/end ردیف dimension باشد، نه اینکه key جاری همه‌ی گذشته را ببلعد. Failure بدون match نباید sale را در inner join بی‌صدا حذف کند (pp. 475–477).

#### زیرسیستم ۱۵: multivalued dimension bridge builder

در این بخش، ETL مجموعه‌ی مشاهده‌شده را به group منحصربه‌فرد یا group قابل‌بازاستفاده تبدیل می‌کند؛ انتخاب ساده و universal نیست. اگر member دارای type 2 باشد bridge نیز time-varying می‌شود. Weighting factor در صورت مبنای منطقی allocation می‌سازد وگرنه نباید ساختگی باشد (pp. 477–478).

#### زیرسیستم ۱۶: late arriving data handler

در این بخش، Late fact نیاز به key تاریخی و احتمالاً اصلاح balance بعدی و اطلاع compliance دارد. Late dimension نوع ۲ ممکن است effective date و foreign key ردیف‌های بعدی را اصلاح کند. برای customer معتبرِ هنوز نرسیده، ردیف dimension با surrogate تازه و attribute موقت ساخته و بعداً type 1 کامل می‌شود تا fact key تغییر نکند؛ دوره‌ی provisional کوتاه اجتناب‌ناپذیر است (pp. 478–479).

#### زیرسیستم ۱۷: dimension manager

در این بخش، Dimension manager منبع واحد conformed dimension و label توافق‌شده و key و type 1/2/3 و version و انتشار هم‌زمان به fact provider است. Version number در همه‌ی ردیف‌ها کمک می‌کند drill across از release یکسان استفاده کند، به‌ویژه در محیط توزیع‌شده (pp. 479–480).

#### زیرسیستم ۱۸: fact provider

در این بخش، Fact provider dimension منتشرشده را دریافت، fact را با key صحیح load و correction و late change را اعمال می‌کند. Aggregate باطل را حذف و بازمحاسبه و base/aggregate را QA و سپس online می‌کند. User باید از update و dimension version و postdated record و تغییر historical aggregate مطلع شود (pp. 480–481).

#### زیرسیستم ۱۹: aggregate builder

در این بخش، Aggregate structure برای performance است و باید با atomic base سازگار بماند. Update incremental سریع‌تر است، ولی تغییر مهم dimension rebuild می‌خواهد؛ aggregate ناسازگار offline می‌شود. Log کوئری کند و حتی کوئری رهاشده به‌سبب کندی، ورودی طراحی است (p. 481).

#### زیرسیستم ۲۰: OLAP cube builder

در این بخش، OLAP توسعه‌ی relational star است، نه رقیب آن؛ relational dimensional schema منبع ترجیحی cube است. Hierarchy پیش از load سالم می‌شود. Type 2 member تازه می‌سازد و با OLAP سازگار است، ولی type 1 بازنویسی تاریخ ممکن است reprocess یا corruption یا drop cube ایجاد کند (pp. 481–482).

#### زیرسیستم ۲۱: data propagation manager

در این بخش، Propagation از presentation به partner و regulator و packaged analytic application و data mining tool داده می‌برد. این نیز ETL است، با تفاوت که target format قابل‌مذاکره نیست و باید دقیقاً طبق specification بیرونی ساخته شود (p. 482).

### مدیریت محیط ETL

موفقیت عملیاتی سه معیار reliability و availability و manageability دارد. Model و BI خوب بدون load به‌موقع و سازگار و قابل‌تکامل منبع قابل‌اعتماد تصمیم نمی‌شود (p. 483).

#### زیرسیستم ۲۲: job scheduler

در این بخش، Scheduler metadata-driven علاوه بر زمان، dependency و file/table readiness و real-time trigger و progress را کنترل می‌کند. Job definition و time/event schedule و metadata capture و database logging و notification لازم است؛ failure customer dimension باید sales وابسته را متوقف کند (pp. 483–485).

#### زیرسیستم ۲۳: backup system

در این بخش، Backup فیزیکی و staging لازم برای restart و archive قابل‌بازیابی باید در window بگنجد و administration و automated operation داشته باشد. Redundancy حذف اشتباه human error را پوشش نمی‌دهد. Archive تعادل هزینه و نیاز history/compliance است و باید در آینده خوانا و مستقل از application منسوخ بماند (pp. 485–486).

#### زیرسیستم ۲۴: recovery و restart

در این بخش، Failure شبکه و database و disk و memory و quality و upgrade غافلگیرکننده پیش‌بینی می‌شود. Commit کوچک و checkpoint و stage و load timestamp یا fact surrogate key امکان resume یا backout می‌دهد. گاهی restart از ابتدا امن‌تر از نجات نیمه‌کاره است و modular process بلای recovery را کوچک می‌کند (pp. 486–488).

#### زیرسیستم ۲۵: version control

در این بخش، Version control snapshot کامل logic و metadata و check-in/out و difference و master release number دارد. برای compliance باید context نرم‌افزاری همراه data archive قابل‌بازیابی باشد تا transform قدیمی دوباره قابل‌اجرا شود (p. 488).

#### زیرسیستم ۲۶: version migration

در این بخش، Migration نسخه‌ی کامل را از development به test و production با rollback و connection متمرکز می‌برد. Test باید مشابه production و schema و index و aggregate و backup و restore و BI deployment قابل‌اسکریپت و آزموده باشد؛ تغییر مستقیم production چرخه را می‌شکند (p. 488).

#### زیرسیستم ۲۷: workflow monitor

در این بخش، Monitor وضعیت pending و running و completed و suspended و record count و error و action و trend را از scheduler می‌گیرد و زمان غیرعادی کم یا زیاد را alert می‌کند. CPU و memory و disk و buffer و database و server نیز برای یافتن bottleneck ثبت می‌شود (p. 489).

فهرست bottleneck از index ضعیف و optimizer و RAM و sort و transformation و I/O تا write/read غیرضروری و rebuild aggregate و CDC دیرهنگام و نبود parallelism و logging و network ادامه دارد. Monitoring باید محل گلوگاه را نشان دهد، نه فقط پیام کندی (pp. 489–490).

#### زیرسیستم ۲۸: sorting system

در این بخش، Sort برای aggregation و join فایل و diagnosis quality است. ETL tool و DBMS و dedicated sort utility گزینه‌اند؛ dedicated sort می‌تواند چند خروجی و break row aggregate بسازد. انتخاب بر اساس کارآمدترین resource در infrastructure واقعی است (p. 490).

#### زیرسیستم ۲۹: lineage و dependency analyzer

در این بخش، Lineage از field نهایی به source و transformation upstream و dependency از source به table و report downstream می‌رود. نخستی برای اثبات پردازش و compliance و دومی برای impact analysis تغییر source استفاده می‌شود (pp. 490–491).

#### زیرسیستم ۳۰: problem escalation

در این بخش، Execution باید hands-off و notification خودکار باشد. Support از help desk به system administrator/DBA و ETL manager و developer می‌رسد. هر notification با نوع و status و resolution در database ثبت می‌شود تا مسئله فقط پیام گذرا نباشد (pp. 491–492).

#### زیرسیستم ۳۱: parallelizing و pipelining

در این بخش، Parallelism برای تحویل در processing window از چند processor یا grid استفاده می‌کند و ترجیحاً خودکار است. Extract با partition منطقی و transformation موازی انجام می‌شود؛ flow دستی با افزودن processor باید بازطراحی نشود و source نباید process متضاد بسازد (p. 492).

#### زیرسیستم ۳۲: security system

در این بخش، Role-based access روی data و metadata و سابقه‌ی دسترسی و اثبات تغییر module لازم است. Transfer حتی پشت firewall secure و production admin کنترل‌شده و backup media محافظت‌شده است؛ تیم ETL نیز بخشی از threat model است (pp. 492–493).

#### زیرسیستم ۳۳: compliance manager

در این بخش، Chain of custody محتوا و وضعیت داده در هر زمان و دسترسی مجاز را حفظ می‌کند. در محدودیت شدید، type 1 و type 3 overwrite ممنوع و همه‌ی change به insert با begin/end تبدیل می‌شود. این الگو نباید بدون دستور روشن compliance officer بر همه‌ی داده تحمیل شود (pp. 493–495).

![Fact تراکنش سازگار با compliance با نسخه‌ی زمانی و منبع و علت تغییر](../figures/19-12.png)

*Figure 19-12 (p. 494): نسخه‌ی تازه با همان fact surrogate key و begin/end version، تاریخ overwrite را حفظ می‌کند.*

در این بخش، Lineage و dependency و version control و backup/restore و security و audit dimension با هم compliance می‌سازند. Hash جدا نگه‌داشته‌شده نزد trusted third party می‌تواند authenticity archive را آزمایش کند و جدول background می‌تواند از BI operational جدا بماند (pp. 494–495).

#### زیرسیستم ۳۴: metadata repository manager

در این بخش، Process و technical و business metadata باید با تعادل میان هیچ و افراط جمع و مدیریت شود. زمان capture در development و مالک metadata manager مشخص لازم است؛ metadata حاصل کار سی و سه زیرسیستم دیگر را قابل‌استفاده نگه می‌دارد (pp. 495–496).

### جمع‌بندی

در این بخش، ETL معماری گسترده‌ای از extract و quality و conformity و delivery و operation است، نه صرفاً سه مرحله. فهم کل requirement و سپس قرار دادن architecture مؤثر، مقدمه‌ی فرایند ساخت فصل ۲۰ است (p. 496).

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

> **In practice:** در reference stack، dlt cursor روی update_date برای CDC است، اما hard delete در source دیده نمی‌شود؛ این شکاف باید با reconciliation یا روش مکمل مدیریت شود. Bronze خام و Silver پاک‌سازی‌شده و Gold ابعادی، نقش extract و clean/conform و deliver را دارند. Airflow dependency و retry و checkpoint، GitLab CI version و migration، Authentik role و Prometheus/OpenTelemetry/Grafana monitor و escalation را پوشش می‌دهند. Errorهای freshness و volume و uniqueness و reconciliation و schema drift باید در قابلی تحلیل ثبت شوند، نه فقط در log زودگذر.
>
> **Your turn:** Loader ساعتی با update_date اجرا می‌شود و ردیفی در source حذف شده، ولی همه‌ی runها موفق‌اند. چرا CDC کامل نیست؟
>
> *Answer:* Cursor فقط ردیف موجود با update_date جدید را می‌بیند و حذف فیزیکی ردیف قدیمی سیگنالی ندارد؛ CDC باید deletion را نیز capture یا با full diff و reconciliation جدا آشکار کند (pp. 451–453).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چهار ناحیه‌ی ۳۴ زیرسیستم و شماره‌هایشان چیست؟**

   *Answer:* Extracting زیرسیستم ۱ تا ۳، cleaning/conforming چهار تا ۸، delivering نه تا ۲۱ و managing بیست‌ودو تا ۳۴ (pp. 449–450).

2. **چرا timed extract صرفاً بر اساس دیروز برای restart مطمئن نیست؟**
   - [ ] چون همیشه کند است
   - [x] چون restart تکرار و skip اجرا می‌تواند داده را حذف یا دو بار load کند
   - [ ] چون فقط XML می‌خواند

   *Answer:* انتخاب زمانی بدون checkpoint وضعیت اجرا را نمی‌داند و duplicate یا missed data می‌سازد (p. 452).

3. پرسش: **Grain اصلی error event fact و detail fact چیست؟**

   *Answer:* یک ردیف برای هر error ایجادشده توسط screen و در detail یک ردیف برای هر field مشارکت‌کننده در record مشخص؛ یک error پیچیده چند detail دارد (pp. 458–460).

4. **چرا در surrogate key pipeline برای late fact نباید همیشه current key گرفت؟**

   *Answer:* Key باید با transaction date و effective start/end ردیف dimension تاریخی مطابقت داشته باشد تا context زمان واقعی رویداد حفظ شود (pp. 476–477).

5. پرسش: **Late dimension با customer معتبر نرسیده چگونه بدون تغییر fact key حل می‌شود؟**

   *Answer:* Surrogate تازه و ردیف dimension با attribute موقت ساخته و بعداً همان ردیف با type 1 کامل می‌شود؛ fact از ابتدا به همین key وصل است (p. 479).

6. پرسش: **Lineage و dependency چه جهت متفاوتی دارند؟**

   *Answer:* Lineage از خروجی به source و transform upstream و dependency از source به خروجی و impact downstream می‌رود (pp. 490–491).
