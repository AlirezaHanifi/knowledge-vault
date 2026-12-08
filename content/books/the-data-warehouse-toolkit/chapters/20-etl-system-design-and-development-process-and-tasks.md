---
book: the-data-warehouse-toolkit
chapter: 20
title: "ETL System Design and Development Process and Tasks"
pages: "497–526"
translated_title: "فرایند و کارهای طراحی و توسعه‌ی ETL"
lang: fa
---

# فصل ۲۰: فرایند و کارهای طراحی و توسعه‌ی ETL

[فصل ۱۹: زیرسیستم‌ها و تکنیک‌های ETL →](19-etl-subsystems-and-techniques.md) · [کتاب](../README.md) · [فصل ۲۱: تحلیل Big Data ←](21-big-data-analytics.md)

## خلاصه

فصل ۲۰ توانایی‌های فصل قبل را به برنامه‌ی ده‌مرحله‌ای ساخت ETL تبدیل می‌کند: طرح کلی، انتخاب ابزار، راهبردهای پیش‌فرض و specification هر table؛ سپس load تاریخی dimension و fact، load افزایشی، aggregate و بهره‌برداری خودکار. بار تاریخی حجم و بازسازی تاریخ دارد، اما بار افزایشی باید بدون دخالت انسان، قابل‌تکرار و قابل‌بازیابی باشد. در پایان، real-time به سه سطح daily و intra-day و instantaneous تقسیم می‌شود تا کاهش latency و از دست رفتن بخشی از quality screen و reconciliation پنهان نماند.

## نکته‌های کلیدی

- **سه پیش‌نیاز پیش از طراحی لازم است**: logical design، معماری high-level و source-to-target mapping همه‌ی data elementها باید آماده باشد (p. 497).
- **برنامه از کل به table می‌رسد**: نمودار منبع و مقصد، انتخاب ETL tool و default strategyها پیش از تبدیل تفصیلی هر table تصمیم‌های مشترک را ثابت می‌کنند (pp. 498–503).
- **یادآوری:** **Load تاریخی و افزایشی یک کار نیستند**: بازسازی type 2 و حجم عظیم، مسئله‌ی نخست است؛ تشخیص change و handling خودکار خطا، مسئله‌ی دوم (pp. 503–518).
- **یادآوری:** **Dimension پیش از key lookup در fact کامل می‌شود**: در load تاریخی، referential integrity را می‌توان دستی بررسی کرد؛ در incremental باید سیاست خطا خودکار باشد (pp. 510–517).
- **یادآوری:** **Parallel بودن به‌خودی‌خود سریع‌تر نیست**: jobهای مستقل باید منابع network و I/O و memory را نیز در نظر بگیرند، نه فقط dependency منطقی را (p. 518).
- **یادآوری:** **Latency کمتر معمولاً اطمینان کمتر می‌آورد**: داده‌ی intra-day provisional و instantaneous ممکن است fragment تراکنش و حتی repudiation داشته باشد و correction شبانه بخواهد (pp. 520–524).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش نمای کلی فرایند ETL — p. 497
- بخش توسعه‌ی برنامه‌ی ETL — p. 498
  - بخش مرحله‌ی ۱: طرح high-level — p. 498
  - بخش مرحله‌ی ۲: انتخاب ETL tool — p. 499
  - بخش مرحله‌ی ۳: راهبردهای پیش‌فرض — p. 500
  - بخش مرحله‌ی ۴: بررسی تفصیلی هر target table — p. 500
  - بخش سند specification سیستم ETL — p. 502
- بخش توسعه‌ی پردازش load تاریخی یک‌باره — p. 503
  - بخش مرحله‌ی ۵: dimensionهای تاریخی — p. 503
  - بخش مرحله‌ی ۶: factهای تاریخی — p. 508
- بخش توسعه‌ی پردازش ETL افزایشی — p. 512
  - بخش مرحله‌ی ۷: dimension افزایشی — p. 512
  - بخش مرحله‌ی ۸: fact افزایشی — p. 515
  - بخش مرحله‌ی ۹: loadهای aggregate و OLAP — p. 519
  - بخش مرحله‌ی ۱۰: بهره‌برداری و automation — p. 519
- بخش پیامدهای real-time — p. 520
  - بخش طبقه‌بندی real-time — p. 521
  - بخش بده‌بستان‌های معماری — p. 522
  - بخش real-time partition — p. 524
- بخش جمع‌بندی — p. 526

## یادداشت‌ها

توسعه‌ی ETL بخش پنهان کوه یخ پروژه‌ی DW/BI است، چون مشکل واقعی در source و operational system پنهان شده و تقریباً همیشه بیشتر از انتظار زمان می‌برد. این برنامه برای ETL tool و hand-coded system هر دو کاربرد دارد و ۳۴ subsystem فصل ۱۹ را در جریان برنامه‌ریزی و ساخت می‌گنجاند (p. 497).

### نمای کلی فرایند ETL

پیش از شروع، logical design و high-level architecture و source-to-target mapping باید موجود باشد. تیم باید بار مجاز extract روی operational source را بداند و جای transformation را آزمایش کند: روی source، روی target یا platform مستقل. ابزار و کارایی هر گزینه در همان محیط سنجیده می‌شود، نه در کاتالوگ محصول (p. 497).

### توسعه‌ی برنامه‌ی ETL

طرح high-level مستقل از technology آغاز می‌شود، ولی انتخاب ETL tool بهتر است پیش از جزئیات انجام شود تا redesign و rework کاهش یابد (p. 498).

#### مرحله‌ی ۱: طرح high-level

نخستین نمودار فقط source و target و پرسش‌های باز را نشان می‌دهد. مثال کتاب شرکت خدماتی با منبع COBOL سی‌ساله است: customer و geography از RDBMS، meter از Access و date از spreadsheet می‌آید و رکورد DMR شامل ۲٬۰۰۰ field و سیزده bucket ماهانه در یک ردیف است. تبدیل unbucketize باید آن را به ردیف‌های ماهانه بشکند؛ عبارت‌هایی مانند نحوه‌ی نگهداری meter type، برچسب نیازمند اصلاح و بازسازی bill در همان نمودار باقی می‌مانند (p. 498).

![طرح کلی staging شرکت خدماتی با منابع و مقصدها و پرسش‌های حل‌نشده](../figures/20-01.png)

*Figure 20-1 (p. 498): نمودار high-level جریان و حجم و مسئله‌های باز را در یک صفحه کنار هم نشان می‌دهد.*

این طرح زنده است و مرتب منتشر می‌شود. نسخه‌ی ساده برای ارتباط خارج از تیم و نسخه‌ی تفصیلی برای مستندات داخلی می‌توانند جدا باشند؛ حذف پرسش باز برای مرتب‌دیده‌شدن، نقش نمودار را از بین می‌برد (pp. 498–499).

#### مرحله‌ی ۲: انتخاب ETL tool

ابزارها flat file و driverهای relational را می‌خوانند، lookup و join و transformation و جریان کنترل و خروجی‌های متنوع می‌سازند. حتی با source ساده و developer خوب، مزیت‌هایی فراتر از کدنویسی کمتر دارند (p. 499):

| توانایی | نقش در چرخه‌ی عمر |
|---|---|
| خودمستندسازی گرافیکی | خوانا کردن جریان در برابر انباشت script و staging table |
| بنیاد metadata | ثبت گام‌های ETL و ارتباط آن‌ها |
| Version control | کار چند developer و بازگشت به release سازگار |
| Transformation پیشرفته | fuzzy matching و deduplication و data mining |
| Parallelism و failover | استفاده‌ی بهتر از resource و ادامه‌ی کار هنگام خرابی resource |
| تبدیل module مجازی به فیزیکی | حرکت از prototype به ساخت اجراشدنی |

منحنی یادگیری شیب دار است و بازگشت سرمایه معمولاً در فاز نخست دیده نمی‌شود. سود اصلی در فازهای بعد و به‌ویژه modification سیستم موجود ظاهر می‌شود؛ بنابراین مقایسه فقط با سرعت ساخت نخستین load ناقص است (p. 499).

#### مرحله‌ی ۳: راهبردهای پیش‌فرض

راهبرد مشترک برای هر source و table تکرار تصمیم‌های یکسان را کم می‌کند، ولی exception در سطح table مجاز است. حداقل هفت تصمیم ثبت می‌شود (p. 500):

1. شیوه‌ی extract هر source: فایل، stream، خواندن log یا روش دیگر؛ در SQL، native extractor در صورت امکان بر ODBC ترجیح دارد.
2. بایگانی extract و staging پیش از transformation، دست‌کم برای یک ماه و گاهی دائمی.
3. پایش quality در ETL برای dimension و به‌ویژه fact، پیش از کشف مشکل توسط business user.
4. سیاست تغییر attribute در SCD و منطق مدیریت آن.
5. الزام availability، زمان آماده‌شدن هر source و ترتیب high-level jobها.
6. طراحی audit تا هر ردیف warehouse مشخص کند چگونه وارد شده است.
7. سازماندهی staging برای نوشتن میانی روی disk، recovery و archive.

#### مرحله‌ی ۴: بررسی تفصیلی هر target table

با نهایی‌شدن mapping، profiling برای هر table و column عمیق‌تر می‌شود. Hierarchy باید پاک و many-to-one باشد: product SKU نباید به بیش از یک category برود. منبع normalized با foreign key میان سطح‌ها اطمینان بهتری می‌دهد؛ spreadsheet روی میز کاربر یا باید پاک‌سازی شود یا صادقانه hierarchy اعلام نشود (pp. 500–501).

![جریان load تفصیلی fact مصرف برق از فایل DMR تا staging و lookup کلیدها](../figures/20-02.png)

*Figure 20-2 (p. 501): unbucketize سیزده ماه، چند مرحله‌ی sort و lookup و سپس bulk load را با dependency نشان می‌دهد.*

در مثال مصرف برق، فایل EBCDIC با ۸۰ ستون و bucket سیزده‌ماهه بدون transformation روی mainframe می‌آید تا بار آن کم بماند. Unbucketize ماه هر usage را مشخص و ردیف پیش از subscribe date را متوقف می‌کند و تقریباً سیزده برابر ردیف می‌سازد. Sort و lookupهای customer و meter و geography و date در staging انجام و خروجی bulk load می‌شود. همه‌ی dimensionها پیش از lookup در fact باید load شوند و dependency گاهی میان خود dimensionها نیز هست (p. 501).

#### سند specification سیستم ETL

در این بخش، Mapping و profiling و physical design و default strategyها در بخش نخست سند جمع می‌شوند. برای historic و incremental هر table، کتاب specification تفصیلی می‌خواهد که این موارد را روشن کند (pp. 502–503):

- طراحی table، حجم تاریخی و افزایشی، دوره‌ی load، partition و late arriving data.
- رفتار هر attribute در SCD، خصوصیت و پنجره‌ی دسترسی source و mapping تفصیلی.
- درباره‌ی Profiling شامل min/max عددی، count distinct و بروز NULL.
- روش extract، tableهای پیش‌نیاز، منطق transformation به شکل pseudocode یا diagram.
- درباره‌ی Precondition مانند فضای file یا database، cleanup و تخمین دشواری ساخت.

نگهداری این سند سنگین است. کتاب واقع‌بینانه می‌گوید حتی نمودار یک‌صفحه‌ای، مدل و mapping و توضیح حدود پنج‌صفحه‌ای، شروع بهتری از بسیاری از تیم‌ها می‌سازد؛ این تسهیل، مجوز حذف dependency و recovery نیست (p. 503).

برای بررسی عمیق source پرمشغله، static snapshot یا sandbox کامل فشار query را از operational system برمی‌دارد. Subset فقط هنگام حجم بسیار زیاد پیشنهاد می‌شود و sandbox بعداً می‌تواند ماده‌ی آموزش شود (p. 503).

### توسعه‌ی پردازش load تاریخی یک‌باره

گاهی کد مشترک historic و incremental را انجام می‌دهد، ولی معمولاً فرایندها جدا و بخش‌هایی از capability قابل‌استفاده‌ی مجددند. ساخت از dimension ساده آغاز و سپس به dimension با type 2 می‌رسد (p. 503).

#### مرحله‌ی ۵: dimensionهای تاریخی

در dimension فقط type 1، وضعیت جاری هر attribute از source گرفته می‌شود. بااین‌حال تبدیل data type، جایگزینی NULL در dimension با default، ادغام چند source، dedup نام و address، decode کد operational و ساخت surrogate key همچنان لازم است. Default برای code ناشناس باید پیش‌بینی شود تا lookup خالی معنای ردیف را از بین نبرد (p. 504).

رابطه‌ی many-to-one را می‌توان با group روی سمت many و count distinct سمت one آزمود. Snowflake در staging گاهی constraint مفید برای hierarchy است، ولی ورود داده‌ی خراب به load جای pre-verification را نمی‌گیرد. وقتی source از پیش normalized است، تکرار همان ساختار در staging معمولاً لازم نیست (p. 505).

پس از حصول یک ردیف برای هر member واقعی، key map در staging، production key را به surrogate integer متصل می‌کند و بعداً fact از همین map استفاده می‌کند. Sequence ابزار مناسب تخصیص است. Bulk load حتی برای table کوچک الگوی مناسب است؛ logging غیرضروری و index می‌تواند کندساز باشد و restart point باید جای recoverability از دست‌رفته را بگیرد. Transformation درون loader با احتیاط و آزمون performance به‌کار می‌رود، چون ممکن است fast path را به پردازش ردیف‌به‌ردیف برگرداند (pp. 506–507).

برای type 2، history باید تا گذشته بازسازی شود، نه فقط از روز راه‌اندازی warehouse؛ این کار دشوار و گاهی ناممکن است. پردازش ترتیبی با cursor یا زبان procedural از SQL ساده مناسب‌تر است. در پایان end date هر نسخه طوری تنظیم می‌شود که gap نباشد: با grain روز، روز پیش از effective date نسخه‌ی بعد؛ با timestamp دقیق، دقیقاً برابر شروع نسخه‌ی بعد (pp. 507–508).

در این بخش، Date dimension معمولاً یک ردیف در روز، از قدیمی‌ترین fact تا افق لازم ساخته می‌شود. Dimension ساختگی دیگر مانند scenario با Actual و Budget نیز ممکن است دستی ساخته شود و representative در data governance باید آن را تأیید کند (p. 508).

#### مرحله‌ی ۶: factهای تاریخی

حجم load تاریخی گاهی هزاران برابر load روزانه است، ولی target هنوز production نیست و چند روز زمان ممکن است قابل‌قبول باشد. Extract باید رکورد بی‌ارزش operational را کنار بگذارد و row count و sum و subtotal برای audit جمع کند. این عددها به report operational و نتیجه‌ی load warehouse گره می‌خورند و tie-back اعتبار می‌سازد. اگر business rule یا timing تفاوت ایجاد کند، اختلاف باید توضیح داده شود، نه اینکه به تطابق ظاهری رسانده شود (pp. 508–509).

در این بخش، Transformation در fact معمولاً کمتر از dimension است. مقدار sentinel مانند `−1` که در source معنای NULL دارد برای measure عددی به NULL واقعی تبدیل می‌شود؛ این رفتار در sum و average درست است. برعکس، foreign key به dimension باید `NOT NULL` باشد و NULL در dimension با default متنی کنترل می‌شود. رکوردهای total سالانه یا geography بالاتر از grain اعلام‌شده نباید در fact روزانه مخلوط شوند و باید حذف یا به aggregate مناسب بروند (p. 509).

در این بخش، Derived fact مانند net profit باید همیشه درست محاسبه شود. اگر همه از view یا OLAP عبور کنند، محاسبه در access time ممکن است؛ اگر physical table مستقیم دیده یا روی مقدار filter و index شود، ذخیره‌ی پیش‌محاسبه‌شده مناسب‌تر است. واحدهای چندگانه نیز همین بده‌بستان را دارند (p. 510).

در این بخش، Surrogate key pipeline آخرین عملیات پیش از load است؛ بقیه‌ی cleansing و transformation تمام شده و فقط natural key با surrogate تعویض می‌شود. در load تاریخی می‌توان برای RI توقف و تحقیق کرد. برای type 2، transaction date باید با `BETWEEN` در start و end ردیف مؤثر در زمان رویداد lookup شود. Join بزرگ relational می‌تواند lookupها را موازی کند، ولی در حجم بسیار بالا، جداسازی type 1 از type 2 یا lookup در ETL tool مناسب‌تر است (pp. 510–511).

در این بخش، Audit key نزدیک پایان pipeline، version اصلی ETL و version قاعده‌ی allocation و شاخص quality را به fact متصل می‌کند. برای load سریع، batch size متناسب engine و row و memory آزموده می‌شود. Partitioning و load موازی partitionها، غیرفعال‌سازی موقت index و constraint با بازسازی و فعال‌سازی مجدد، چرخه‌ی کنترل‌شده‌ی performance است (pp. 511–512).

### توسعه‌ی پردازش ETL افزایشی

چالش نخست یافتن insert و update و delete است. پس از آن، business rule بسیار شبیه historic است، اما update و delete گران‌تر از insertاند و automation کامل ضروری می‌شود (p. 512).

#### مرحله‌ی ۷: dimension افزایشی

در این بخش، Snapshot کامل dimension ساده‌ترین extract است و transformation تغییر را می‌یابد؛ در dimension بزرگ، خواندن فقط changed row ارزشمندتر است. Natural key operational یک attribute عادی است، نه surrogate primary key. Lookup ناموفق روی natural key یعنی member جدید؛ start date زمان ظاهرشدن و end date پیش‌فرض بسیار دور، نه NULL، برای current row ثبت می‌شود (p. 513).

مقایسه‌ی column-by-column در dimension بزرگ کند است. Hash جداگانه‌ی attributeهای type 1 و type 2، دو مقدار کوتاه برای تشخیص سریع تغییر می‌سازد، مشروط بر محاسبه‌ی کاملاً یکسان در stored row و ورودی. Syntax مانند `EXCEPT` نیز ممکن است کمک کند. حذف member در source معمولاً مجوز delete در warehouse نیست، زیرا fact تاریخی هنوز به آن وصل است (pp. 513–514).

![فلوچارت تصمیم برای ردیف جدید و تغییر type 1 و type 2 در dimension](../figures/20-05.png)

*Figure 20-5 (p. 515): ردیف جدید insert می‌شود، ردیف بدون تغییر تمام می‌شود و type 2 نسخه‌ی جاری را بسته و ردیف تازه با surrogate جدید می‌سازد.*

در این بخش، Type 1 معمولاً در همه‌ی نسخه‌های همان entity بازنویسی می‌شود. Type 2 ردیف current قبلی را با end date و flag بسته و نسخه‌ی تازه با key و start date جدید اضافه می‌کند. Type 3 تغییر schema می‌خواهد و معمولاً تغییر یک‌باره‌ی model است، نه فرایند خودکار هر load (pp. 514–515).

#### مرحله‌ی ۸: fact افزایشی

بار تاریخی را می‌توان برای بررسی متوقف کرد، اما incremental باید تماماً خودکار باشد. Copy خام و دست‌نخورده‌ی extract بلافاصله در staging نوشته و quality measure روی همان داده حساب می‌شود. این staging سه نقش archive و نقطه‌ی آغاز پس از quality verification و restart دارد (pp. 515–516).

خطای RI در pipeline روش خودکار می‌خواهد. توقف معمولاً مفید نیست؛ دورریز فقط وقتی مجاز است که ردیف واقعاً بیرون requirement باشد؛ suspense ردیف را برای تحلیل نگه می‌دارد ولی در financial system کامل‌بودن را تهدید می‌کند. راه ترجیحی کتاب ساخت dummy dimension با همان unknown natural key و surrogate تازه و تکمیل بعدی آن با type 1 است. نگاشت همه‌ی keyهای ناشناس به یک Unknown مشترک توصیه نمی‌شود، چون entityهای متفاوت را در هم می‌آمیزد (p. 516).

در این بخش، Lookup افزایشی معمولاً current version dimension را می‌بیند. Late fact اما باید به نسخه‌ای وصل شود که در زمان وقوع fact معتبر بوده؛ بنابراین effective-date lookup دوباره لازم می‌شود. در dimension تماماً type 1 این مشکل زمانی وجود ندارد (p. 517).

در این بخش، Fast load برای target خالی یا بدون index شرایط سخت دارد؛ در incremental معمولی insert ساده بهتر از rebuild کامل است. Fact بزرگ partition می‌شود و partition خالی جدید fast load می‌گیرد. Partition روزانه در history بلند باید به هفتگی یا ماهانه consolidate شود. Periodic snapshot ماه جاری را می‌توان با partition ماهانه دوباره load کرد؛ accumulating snapshot با update مکرر گران است، هرچند معمولاً کوچک‌تر از دو fact دیگر است (pp. 517–518).

کوتاه‌کردن window با load مکرر، preprocessing در طول روز و parallelism ممکن است. موازی‌سازی باید job مستقل بسازد و resource contention را بسنجد؛ اجرای هم‌زمان همه‌ی RI check ممکن است به‌سبب رقابت network و I/O و memory حتی از اجرای ترتیبی کندتر شود. Load در partition یا table آفلاین و swap سریع، availability را با downtime کم بهتر می‌کند (pp. 518–519).

#### مرحله‌ی ۹: loadهای aggregate و OLAP

در این بخش، Aggregate از نظر منطقی نتیجه‌ی query بزرگ ذخیره‌شده است، ولی load window ممکن است aggregate مجدد از atomic fact بزرگ را نپذیرد. ماه جاری باید با روز تازه update یا rebuild شود. Type 1 روی attribute مورد استفاده‌ی aggregate، fact را از گروه قدیم خارج و به گروه جدید می‌برد. شرط اصلی sync بودن است: query روی detail و aggregate نباید دو پاسخ متفاوت بدهد (p. 519).

#### مرحله‌ی ۱۰: بهره‌برداری و automation

عملیات ایده‌آل lights-out است. Scheduler زمان و dependency و readiness فایل یا event را کنترل می‌کند؛ script نیز می‌تواند job را از command line صدا بزند. Exception قابل‌پیش‌بینی مانند early arriving fact یا NULL غیرمنتظره باید از ابتدا handling داشته باشد (pp. 519–520).

برای خطای غیرمنتظره مانند داده‌ی خراب یا قطع برق، recovery در طراحی لحاظ می‌شود. کتاب surrogate key یک‌ستونی و متوالی برای fact پیشنهاد می‌کند تا load نیمه‌کاره از نقطه‌ی قابل‌اتکا resume یا با محدوده‌ی key مشخص back out شود. این key operational نیست؛ ابزار مرزبندی یک batch قابل‌بازیابی است (p. 520).

### پیامدهای real-time

پرسش بدون قید «real-time می‌خواهید؟» پاسخ مفیدی نمی‌دهد. نیاز دقیق business باید latency و معماری و میزان پذیرش نتیجه‌ی موقت را مشخص کند (pp. 520–521).

#### طبقه‌بندی real-time

| سطح | تحویل و داده | کیفیت و اصلاح |
|---|---|---|
| Daily | Batch پس از readiness فایل؛ مجموعه‌ی کامل تراکنش | Reconciled و نهایی؛ هر سه screen ممکن |
| Intra-day | Microbatch چندبار در روز؛ تراکنش منفرد در hot fact | Provisional؛ column و structure screen، بدون business rule screen و correction شبانه |
| Instantaneous | EII یا streaming از source؛ fragment تراکنش، جدا از fact table | Provisional؛ فقط column screen و احتمال update یا repudiation شبانه |

![مقایسه‌ی daily و intra-day و instantaneous از نظر پردازش و quality screen و نهایی‌بودن](../figures/20-06.png)

*Figure 20-6 (p. 521): هرچه تحویل سریع‌تر می‌شود، reconciliation و business rule screening و کامل‌بودن مجموعه‌ی تراکنش محدودتر می‌شود.*

در این بخش، Instantaneous وضعیت source را هم‌زمان نشان می‌دهد و معمولاً EII روی source است؛ query پیچیده باید محدود شود و cache در pipeline وجود ندارد. Intra-day چندبار به‌روز می‌شود ولی truth مطلق لحظه‌ای را تضمین نمی‌کند و با microbatch از CDC و extract عبور می‌کند. Daily منتظر reconciliation و فایل پایدار پایان روز می‌ماند و simplest extract را دارد (pp. 521–522).

#### بده‌بستان‌های معماری

جایگزینی batch با message queue یا transaction log، داده‌ی خام و ناقص احتمالی و foreign key حل‌نشده می‌آورد. ممکن است transaction بعدی تصویر را تغییر دهد و flow موازی batch هر ۲۴ ساعت برای correction یا replacement لازم شود. بازتولید business rule پیچیده‌ی source در ETL نیز خطر انحراف دارد (pp. 522–523).

با کاهش زمان، column screen و decode ساده باقی می‌مانند، اما structure و business rule screen که چند field و record و table می‌خواهند ممکن است حذف شوند. نتیجه باید provisional برچسب بخورد و مسیر batch نتیجه‌ی checked را periodically جایگزین کند. Fact زودرس ممکن است با dimension قدیمی یا generic همراه شود و پنجره‌ای موقت از ناسازگاری context بسازد (p. 523).

حذف staging در EII مستقیم، backup و recovery و archive و compliance را به پرسش می‌کشاند. باید روشن شود آیا تیم DW/BI هنوز مسئول آن‌هاست یا مسئولیت به operational source منتقل شده است؛ سرعت، تعهد governance را خودبه‌خود منتفی نمی‌کند (p. 524).

#### Real-time partition

در این بخش، Partition داغ، سری زمانی static warehouse را تا لحظه‌ی جاری امتداد می‌دهد. باید activity پس از آخرین update را داشته باشد، grain و content همان fact را حفظ کند، بسیار سبک‌index یا بدون index برای load پیوسته باشد و برای query سریع ترجیحاً در memory پین شود. این الگو برای transaction و periodic snapshot کاربرد دارد؛ کتاب نیازی برای accumulating snapshot ندیده است (pp. 524–525).

در مثال transaction، ۱۰ میلیون ردیف ۴۰بایتی روزانه حدود ۴۰۰ مگابایت می‌سازد؛ slice روز جاری برخلاف history بزرگ و indexed می‌تواند ۴۰۰ مگابایتی و در memory باشد. در مثال periodic بانکی، ۱۵ میلیون حساب و ۳۶ ماه، ۵۴۰ میلیون ردیف history می‌سازد و partition داغ فقط ماه در حال شکل‌گیری را نگه می‌دارد. پایان ماه، آن partition می‌تواند با static fact ادغام و دوباره خالی شود (p. 525).

### جمع‌بندی

بزرگ‌ترین تفکیک طراحی، initial historic load در برابر ongoing incremental load است. ETL باید سال‌ها و با تغییر افراد maintainable و scalable بماند؛ به همین دلیل کتاب با وجود هزینه و learning curve، commercial ETL tool را عموماً بر کتابخانه‌ی script ترجیح می‌دهد. در real-time نیز user باید مشارکت آگاهانه در بده‌بستان latency و quality داشته باشد (p. 526).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| ETL tool | Metadata و version control و parallelism و maintainability | هزینه و learning curve؛ بازگشت معمولاً پس از فاز نخست (p. 499) |
| Sandbox کامل source | Profiling و توسعه بدون فشار operational | ذخیره‌ی نسخه‌ی اضافی؛ subset فقط برای حجم بسیار زیاد (p. 503) |
| Load تاریخی متوقفشدنی | تحقیق دستی RI و بازسازی history | برای عملیات مداوم مناسب نیست (pp. 510–516) |
| Dummy dimension برای natural key ناشناس | حفظ fact و امکان تکمیل بعدی همان member | Attribute موقت و نیاز به reconciliation (p. 516) |
| Partition و swap | Load سریع و downtime کوتاه | پیچیدگی عملیات و مدیریت تعداد partition (pp. 517–519) |
| Parallel job | کوتاه‌تر شدن window | رقابت بر resource ممکن است سود را معکوس کند (p. 518) |
| Instantaneous EII | تازه‌ترین وضعیت source | Query محدود، staging کم و نتیجه‌ی provisional (pp. 521–524) |
| Real-time partition در memory | Query و load سریع روی برش کوچک جاری | جداسازی administration و نیاز به correction و ادغام با static data (pp. 524–525) |

## فراتر از کتاب

- از نظر vault، سند ETL specification قرارداد اجرا و بازیابی است، نه ضمیمه‌ی اداری mapping. حجم و dependency و late data و cleanup در یک جا کنار هم، تست failure را از ابتدا به بخشی از طراحی تبدیل می‌کنند.
- جدول سه‌سطحی real-time را می‌توان به قرارداد انتشار معنایی خواند: «نهایی»، «موقت با correction» و «موقت با احتمال ابطال» سه محصول داده‌ی متفاوت‌اند. یک timestamp تازگی به‌تنهایی این تفاوت را به user منتقل نمی‌کند.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۵](05-procurement.md) نوع‌های SCD، [فصل ۱۸](18-dimensional-modeling-process-and-tasks.md) mapping و specification، [فصل ۱۹](19-etl-subsystems-and-techniques.md) capabilityها و [فصل ۲۱](21-big-data-analytics.md) cacheهای با latency متفاوت را به این فرایند وصل می‌کنند.

> **In practice:** در reference stack، dlt با cursor روی update_date برای incremental load استفاده می‌شود و Bronze نسخه‌ی خام نزدیک به extract staging است. Silver پاک‌سازی و Gold مدل ابعادی را می‌سازد؛ surrogate key در Gold و lookup زمانی type 2 باید پیش از انتشار fact کامل شود. Airflow dependency و retry و checkpoint، GitLab CI انتشار versionشده و Great Expectations quality gate را اجرا می‌کند. اگر dashboard سریع‌تر روی Silver موقت بماند، باید status موقت و reconciliation بعدی با Gold روشن باشد؛ job سبز به‌تنهایی صحت late data یا hard delete را ثابت نمی‌کند.
>
> **Your turn:** برای KPI ساعتی، pipeline مستقیم به dashboard داده می‌فرستد و بعداً fact اصلاح‌شده با model رسمی متفاوت می‌شود. کدام بخش طراحی ناقص است؟
>
> *Answer:* قرارداد provisional و مسیر correction موازی روشن نیست. داده‌ی سریع باید وضعیت موقت و محدودیت quality screen را نشان دهد و load کامل‌تر، نتیجه را periodic اصلاح یا جایگزین کند (pp. 521–524).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا dimension پیش از surrogate key lookup در fact باید کامل شود؟**

   *Answer:* Member تازه و type 2 change باید key آماده داشته باشند تا fact به key مؤثر و موجود وصل شود و referential integrity حفظ شود (pp. 501 و 510).

2. پرسش: **End date در بازسازی type 2 چگونه تعیین می‌شود؟**
   - [ ] همیشه NULL
   - [x] بدون gap؛ روز قبل از شروع نسخه‌ی بعد برای grain روز یا دقیقاً شروع بعدی برای timestamp دقیق
   - [ ] همیشه آخر سال جاری

   *Answer:* بازه‌های مؤثر باید پیوسته باشند و قاعده به grain زمانی date بستگی دارد (pp. 507–508).

3. **چرا نگاشت همه‌ی unknown natural keyها به یک Unknown مشترک توصیه نمی‌شود؟**

   *Answer:* Entityهای ناشناس متفاوت در یک member تجمع می‌کنند؛ dummy row جدا برای هر natural key امکان تکمیل بعدی همان entity را حفظ می‌کند (p. 516).

4. **چرا parallel check همه‌ی dimensionها ممکن است کندتر از اجرای ترتیبی شود؟**

   *Answer:* Jobهای هم‌زمان بر network و I/O و memory رقابت می‌کنند؛ استقلال منطقی بدون ظرفیت resource تضمین performance نیست (p. 518).

5. **تفاوت daily و intra-day در نهایی‌بودن نتیجه چیست؟**

   *Answer:* Daily پس از reconciliation و با مجموعه‌ی کامل معمولاً نهایی است؛ intra-day provisional است و نتیجه در correction شبانه به‌روز می‌شود (pp. 521–522).

6. **چهار ویژگی real-time partition کدام‌اند؟**

   *Answer:* شامل activity پس از آخرین static load، هم‌grain با fact اصلی، بسیار سبک‌index برای load پیوسته و ترجیحاً پین‌شده در memory برای query سریع (p. 524).
