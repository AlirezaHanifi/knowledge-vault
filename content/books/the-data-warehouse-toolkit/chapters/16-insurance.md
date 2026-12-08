---
book: the-data-warehouse-toolkit
chapter: 16
title: "Insurance"
pages: "375–401"
translated_title: "بیمه"
lang: fa
---

# فصل ۱۶: بیمه

[فصل ۱۵: تجارت الکترونیک →](15-electronic-commerce.md) · [کتاب](../README.md) · [فصل ۱۷: مرور چرخه‌ی حیات Kimball ←](17-kimball-dw-bi-lifecycle-overview.md)

## خلاصه

فصل ۱۶ بیشتر تکنیک‌های پیشین را در بیمه‌ی اموال و مسئولیت کنار هم می‌گذارد. زنجیره‌ی policy و premium و claim به transaction و periodic snapshot و accumulating snapshot مکمل نیاز دارد؛ written premium با earned premium یکی نیست و workflow خسارت را نمی‌توان فقط با رویدادهای اتمی یا وضعیت فعلی توضیح داد. Conformed dimension و fact، supertype/subtype و bridge، مدل یکپارچه را از جزیره‌های خط کسب‌وکار جدا نگه می‌دارند.

## نکته‌های کلیدی

- **رویداد policy و درآمد premium دو فرایند مکمل‌اند**: جمع transactionها به‌تنهایی revenue را نمی‌سازد، چون بیمه پیش از ارائه‌ی پوشش پول می‌گیرد و درآمد در گذر زمان earned می‌شود (pp. 377–378).
- **یادآوری:** **Transaction date و effective date نقش متفاوت دارند**: نخستین زمان ورود به operational system و دومین زمان اثر قانونی است و هر دو به یک date dimension فیزیکی وصل می‌شوند (p. 380).
- **یادآوری:** **Snapshot ماهانه منبعی جدا از transaction دارد**: grain آن یک ردیف برای هر coverage و covered item روی policy در هر ماه است و written و earned را مستقیم از سیستم revenue recognition می‌گیرد (pp. 385–387).
- **یادآوری:** **Claim سه دید لازم دارد**: transaction برای هر task، accumulating snapshot برای وضعیت و lag کل خسارت، و در خسارت چندساله periodic snapshot برای هر بازه (pp. 390–395).
- **یادآوری:** **Supertype/subtype تفاوت محصول را کنترل می‌کند**: attribute اختصاصی به subtype dimension و fact ناسازگار خط کسب‌وکار به snapshot جداگانه می‌رود، بی‌آن‌که enterprise view از بین برود (pp. 384–388).
- **یادآوری:** **Grain و conformity مهم‌ترین مرزهای طراحی‌اند**: مجموع دوره یا منطقه را نباید در fact اتمی نشاند و revenue هم‌نام با تعریف ناهمگون نباید conformed تلقی شود (pp. 399–401).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مطالعه‌ی موردی بیمه — p. 376
  - بخش زنجیره‌ی ارزش بیمه — p. 377
  - بخش پیش‌نویس ماتریس bus — p. 378
- بخش transactionهای policy — p. 379
  - بخش نقش‌آفرینی dimension — p. 380
  - بخش slowly changing dimension — p. 380
  - بخش mini-dimension برای dimension بزرگ یا پرتغییر — p. 381
  - بخش attribute چندمقداری dimension — p. 382
  - بخش attribute عددی به‌عنوان fact یا dimension — p. 382
  - بخش degenerate dimension — p. 383
  - بخش dimension کم‌تنوع — p. 383
  - بخش audit dimension — p. 383
  - بخش fact تراکنش policy — p. 383
  - بخش محصول ناهمگون supertype و subtype — p. 384
  - بخش accumulating snapshot مکمل policy — p. 384
- بخش periodic snapshot حق‌بیمه — p. 385
  - بخش conformed dimension — p. 386
  - بخش conformed fact — p. 386
  - بخش fact پرداخت پیش از خدمت — p. 386
  - بخش بازبینی supertype و subtype ناهمگون — p. 387
  - بخش بازبینی dimension چندمقداری — p. 388
- بخش پیش‌زمینه‌ی بیشتر مطالعه‌ی موردی بیمه — p. 388
  - بخش ماتریس bus به‌روزشده‌ی بیمه — p. 389
  - بخش ماتریس bus پیاده‌سازی تفصیلی — p. 390
- بخش transactionهای خسارت — p. 390
  - بخش junk dimension تراکنش در برابر profile — p. 392
- بخش accumulating snapshot خسارت — p. 392
  - بخش accumulating snapshot برای workflow پیچیده — p. 393
  - بخش accumulating snapshot بازه‌ی زمانی — p. 394
  - بخش periodic snapshot به‌جای accumulating snapshot — p. 395
- بخش periodic snapshot تلفیقی policy و خسارت — p. 395
- بخش رویداد factless تصادف — p. 396
- بخش خطاهای رایج مدل‌سازی ابعادی که باید اجتناب شوند — p. 397
  - بخش خطای ۱۰: قرار دادن attribute متنی در fact — p. 397
  - بخش خطای ۹: محدود کردن descriptor کامل برای صرفه‌جویی فضا — p. 398
  - بخش خطای ۸: شکستن hierarchy به چند dimension — p. 398
  - بخش خطای ۷: نادیده گرفتن ردیابی تغییر dimension — p. 398
  - بخش خطای ۶: حل همه‌ی مشکلات performance با hardware بیشتر — p. 399
  - بخش خطای ۵: استفاده از operational key برای join — p. 399
  - بخش خطای ۴: اعلام و رعایت نکردن grain — p. 399
  - بخش خطای ۳: طراحی مدل ابعادی بر اساس report — p. 400
  - بخش خطای ۲: انتظار کوئری داده‌ی اتمی normalized از کاربر — p. 400
  - بخش خطای ۱: conform نکردن fact و dimension — p. 400
- بخش جمع‌بندی — p. 401

## یادداشت‌ها

این مطالعه‌ی موردی برای insurer بزرگ automobile و homeowner و personal property نوشته شده است. مصاحبه‌ها نشان می‌دهد operational data فراوان اما پراکنده است؛ یک policyholder ممکن است در سیستم‌های خطوط مختلف چند بار شناسایی شود و repositoryهای مستقل نتیجه‌ی مدیریتی ناسازگار تولید کنند. هدف، مشتری‌محوری و دسترسی به detail و summary در سطح enterprise و line of business است (pp. 376–377).

### مطالعه‌ی موردی بیمه

تیم enterprise DW/BI برای شکستن silo تشکیل می‌شود. راه‌حل، کپی‌کردن دوباره‌ی منابع برای نیاز کوتاه‌مدت هر گروه نیست؛ integrated asset و معنای مشترک وضعیت کسب‌وکار باید با جزئیات قابل‌تحلیل همراه شود (p. 377).

#### زنجیره‌ی ارزش بیمه

زنجیره‌ی اصلی صدور policy و دریافت premium و پردازش claim است. تحلیل باید coverage و covered item و policyholder و sales distribution channel را هم در نمای enterprise و هم در ویژگی‌های هر خط کسب‌وکار پوشش دهد (pp. 377–378).

در این بخش، Transactionهای policy را می‌توان در یک fact قرار داد، مگر آنکه metric یا dimension یا تحلیل quoting و rating و underwriting جدایشان کند. اما premium ماهانه از منبع و منطق دیگری می‌آید؛ چون مشتری پیش از خدمت پرداخت می‌کند، transaction لزوماً قطعه‌ای از revenue نیست و snapshot جایگزین صرفاً خلاصه‌شده‌ی transaction نیست (p. 378).

#### پیش‌نویس ماتریس bus

پیش‌نویس دو ردیف policy transaction و monthly premium snapshot دارد. Date و policyholder و employee و coverage و covered item و policy ستون‌های اصلی‌اند. در این مرحله همه‌ی dimensionها نوشته نمی‌شوند؛ تمرکز بر dimension مشترکی است که در بیش از یک schema استفاده می‌شود (pp. 378–379).

### بررسی Transactionهای policy

در این بخش، Coverage محصول بیمه است و روی covered item مشخص، مانند خانه یا خودرو، اعمال می‌شود. Agent می‌فروشد، actuary نرخ را تعیین و underwriter مسئولیت نهایی پذیرش را دارد. Operational system رویدادهای create و alter و cancel و rate و underwrite و دلایل decline را ثبت می‌کند (p. 379).

در این بخش، Grain یک ردیف برای هر policy transaction منفرد است. Date و policyholder و employee و coverage و covered item و policy number و transaction type بیشترین context ممکن را به اتمی‌ترین رویداد می‌دهند (p. 380).

#### نقش‌آفرینی dimension

در این بخش، Transaction date زمان ورود operational و effective date زمان اثر قانونی است. دو foreign key نام مستقل دارند و از یک date table فیزیکی با view و نام ستون متمایز استفاده می‌کنند (p. 380).

#### Slowly changing dimension

در این بخش، Type 1 برای اصلاح date of birth مقدار قبلی را بازنویسی می‌کند و همه‌ی تاریخ با descriptor جدید دیده می‌شود. Type 2 برای ZIP code مهم در pricing و risk، ردیف و surrogate key تازه می‌سازد؛ fact تاریخی دست‌نخورده و fact آینده به profile تازه وصل می‌شود (pp. 380–381).

در این بخش، Type 3 برای بازطراحی segment، ستون historical را در کنار مقدار جدید نگه می‌دارد تا هر دو طبقه‌بندی موقتاً قابل‌تحلیل باشند. این روش برای چند نسخه‌ی تاریخ یا attribute متعدد پیچیده می‌شود. Type 2 نیز در policyholder بزرگ بار ETL و رشد ردیف دارد و mini-dimension را جذاب می‌کند (pp. 380–381).

#### بررسی Mini-dimension برای dimension بزرگ یا پرتغییر

در این بخش، Attribute پرتغییر و حساس policyholder یا covered item در type 4 mini-dimension جدا و مستقیم به fact وصل می‌شود. اگر ترکیب‌های ممکن از قبل ساخته شده باشند، تغییر فقط key متفاوت در fact آینده می‌گذارد. Descriptor متنی covered item به‌عنوان fact ذخیره نمی‌شود، چون برای constraint و label لازم است (pp. 381–382).

#### بررسی Attribute چندمقداری dimension

مشتری تجاری ممکن است چند SIC یا NAICS داشته باشد. Industry classification bridge مجموعه‌ی codeها را به customer یا fact وصل می‌کند؛ weighting factor سهم واقعی صنایع را حفظ و ردیف Unknown نبود code معتبر را پوشش می‌دهد (p. 382).

#### بررسی Attribute عددی به‌عنوان fact یا dimension

در این بخش، Appraised value خانه عددی پیوسته و متغیر در زمان است، پس fact محسوب می‌شود؛ value range توصیفی در dimension برای grouping مناسب است. Coverage limit استاندارد مانند Replacement Value یا Up to $250,000 descriptor dimension است (p. 382).

#### Degenerate dimension

در این بخش، Policy number زمانی degenerate است که descriptorهای header در dimensionهای دیگر استخراج شده باشند. اگر risk grade کلی policy واقعاً به خود policy تعلق داشته باشد، policy dimension لازم می‌شود و number دیگر degenerate نیست (p. 383).

#### بررسی Dimension کم‌تنوع

در این بخش، Transaction type و reason حتی با کمتر از ۵۰ ردیف، dimension مستقل می‌مانند. کوچک‌بودن جدول دلیل انتقال attribute فیلترشونده و label‌ساز به fact نیست (p. 383).

#### Audit dimension

در این بخش، Audit dimension lineage ردیف fact را با زمان extract و source table و نسخه‌ی software ثبت می‌کند. Key آن metadata فرایند ETL را به اندازه‌ی operational متصل می‌سازد (p. 383).

#### بررسی Fact تراکنش policy

![Fact تراکنش policy با دو نقش تاریخ و طرف‌ها و پوشش و نوع و audit و دو شماره‌ی degenerate](../figures/16-02.png)

*Figure 16-2 (p. 384): fact تراکنش policy عمدتاً key است و تنها amount آن با transaction type معنا می‌گیرد.*

در این بخش، Fact اتمی با وجود فقط یک numeric fact، dimensionality غنی دارد. چون نوع‌های ناهمگون transaction در یک grain قرار گرفته‌اند، نام amount نمی‌تواند اختصاصی‌تر از Policy Transaction Dollar Amount باشد؛ نوع رویداد تفسیر عدد را می‌دهد (pp. 383–384).

#### محصول ناهمگون supertype و subtype

برای automobile و homeowner و دیگر خطوط، subtype dimension برای coverage و covered item descriptor اختصاصی را اضافه می‌کند. در transaction metricها بین خطوط فرق نمی‌کند، بنابراین fact جدا لازم نیست؛ view می‌تواند ردیف‌های یک subtype را از supertype fact نشان دهد و key تازه‌ای ساخته نمی‌شود (p. 384).

#### بررسی Accumulating snapshot مکمل policy

در این بخش، Grain محتمل یک ردیف برای هر coverage و covered item روی policy است و quoted و rated و underwritten و effective و renewed و expired را در نقش date می‌آورد. Agent و underwriter نقش employee می‌شوند و transaction type حذف می‌شود (pp. 384–385).

این snapshot lifespan و lag milestone را روشن می‌کند، ولی هر transaction و outlier غیرمعمول را حفظ نمی‌کند. بنابراین مکمل transaction است، نه جایگزین آن (p. 385).

### بررسی Periodic snapshot حق‌بیمه

در این بخش، Grain یک ردیف برای هر coverage و covered item روی policy در هر ماه است. بازکردن وضعیت in-force یا revenue با rolling forward تمام transactionها و قواعد recognition پیچیده و پرهزینه است؛ companion snapshot این مسئله را جدا حل می‌کند (pp. 385–386).

#### Conformed dimension

در این بخش، Policyholder و covered item و coverage همان dimensionهای قبلی‌اند و month، rollup سازگار date روزانه است. Agent مفید باقی می‌ماند، ولی transaction type در grain ماهانه معنا ندارد و status برای new یا cancellation جای آن را می‌گیرد (p. 386).

#### Conformed fact

در این بخش، Fact هم‌نام در snapshot و consolidated table باید تعریف و label سازگار داشته باشد. اگر تعریف یکسان نیست، نام نیز باید متفاوت باشد تا کاربر شباهت لفظی را یکسان‌بودن معنا نپندارد (p. 386).

#### بررسی Fact پرداخت پیش از خدمت

![Snapshot ماهانه‌ی premium با written و earned و وضعیت policy](../figures/16-04.png)

*Figure 16-4 (p. 387): snapshot ماهانه written premium و earned premium را در کنار status نگه می‌دارد.*

مثال کتاب قرارداد سالانه‌ی ۶۰۰ دلاری در ۱ ژانویه است: written ژانویه ۶۰۰ و earned آن ۵۰ دلار است؛ در فوریه written صفر و earned ۵۰ دلار است. با لغو در ۳۱ مارس، earned مارس ۵۰ و written منفی ۴۵۰ دلار می‌شود و سپس جریان earned متوقف می‌شود (p. 387).

قواعد upgrade و downgrade میان‌ماه معمولاً پیچیده‌اند؛ بهتر است earned از operational revenue recognition system بیاید، نه اینکه BI application دوباره همه‌ی قواعد را تقلید کند. Transaction و snapshot برای فراوانی و زمان‌بندی و earned revenue هر دو لازم‌اند (pp. 386–387).

#### بازبینی supertype و subtype ناهمگون

در snapshot، fact اختصاصی خطوط ممکن است ناسازگار باشد و قرار دادن همه در یک ردیف، null فراوان بسازد. بنابراین علاوه بر supertype ماهانه، subtype snapshot فیزیکی برای هر line of business ساخته می‌شود. Fact مشترک در subtype هم کپی می‌شود تا تحلیل درون خط به دو fact بزرگ نیاز نداشته باشد (p. 387).

#### بازبینی dimension چندمقداری

چند insured driver با bridge به policy وصل می‌شوند و weighting factor سهم هر راننده از premium است. Effective و expiration date تغییر رابطه را نشان می‌دهد؛ توسعه‌ی آن می‌تواند به factless fact برای رابطه‌ی policy و policyholder و covered item و driver در زمان برسد (p. 388).

### پیش‌زمینه‌ی بیشتر مطالعه‌ی موردی بیمه

در این بخش، Claim پس از effective‌شدن policy روی coverage و covered item باز می‌شود. Claimant ممکن است policyholder یا شخص تازه باشد. Reserve برآورد اولیه‌ی liability است و با اطلاعات بیشتر تغییر می‌کند؛ investigation و task و expert و payment و salvage و close و reopen جریان خسارت را می‌سازند (pp. 388–389).

#### ماتریس bus به‌روزشده‌ی بیمه

ردیف claim transaction به matrix اضافه می‌شود. Date و policyholder و coverage و covered item و employee و policy باز استفاده و claim و claimant و third-party payee افزوده می‌شوند. لغزش بین open و payment و close و reopen، نیاز به transaction و دید طول عمر را هم‌زمان آشکار می‌کند (p. 389).

#### ماتریس bus پیاده‌سازی تفصیلی

در planning هر ردیف business process کلی است، اما در implementation هر fact table یا OLAP cube ردیف مستقل با grain و metric می‌گیرد. برای insurance، corporate و auto و home transaction و premium، claim workflow و accident involvement در یک نمای تفصیلی کنار هم قرار می‌گیرند (pp. 390–391).

### بررسی Transactionهای خسارت

در این بخش، Open و reopen و close، set و reset و close reserve، salvage، inspection و interview، lawsuit، payment و subrogation نوع‌های task هستند. Claim transaction و effective date، employee انجام‌دهنده‌ی task و agent نقش‌های جداگانه‌اند (p. 390).

در این بخش، Claimant و third-party payee غالباً dirty dimension هستند، چون شناسایی پایدار طرف‌ها بین خسارت‌ها دشوار است و payee ممکن است عمداً هویت خود را مبهم کند. Claim transaction number و policy number به‌عنوان degenerate و amount به‌عنوان fact اتمی ثبت می‌شوند (pp. 390–392).

#### بررسی Junk dimension تراکنش در برابر profile

در این بخش، Address محل loss یا narrative رویداد high-cardinality است و به claim dimension تعلق دارد. اما روش گزارش loss و catastrophe indicator کم‌تنوع در claim profile junk dimension با یک ردیف برای هر ترکیب منحصربه‌فرد قرار می‌گیرد؛ ساختن dimension تقریباً هم‌اندازه‌ی fact برای این codeها اجتناب می‌شود (p. 392).

### بررسی Accumulating snapshot خسارت

![Workflow خسارت با هفت تاریخ milestone و مبلغ انباشته و lag و تعداد transaction](../figures/16-09.png)

*Figure 16-9 (p. 393): یک ردیف برای هر claim هنگام open ساخته و تا close نهایی به‌روز می‌شود.*

در این بخش، Transactionها به‌صورت incremental، مثلاً در پایان روز، به جلو roll می‌شوند. Reserve اولیه و فعلی، paid و salvage و subrogation و تعداد transaction و lagها measure انباشته‌اند. Employee و payee و transaction type ویژه رویداد منفرد حذف و status برای open و closed و reopened اضافه می‌شود (pp. 392–393).

در این بخش، Lag می‌تواند تفاضل خام date یا محاسبه‌ی workday باشد. در accumulating snapshot پرسش open-to-first-payment مستقیم است و نیازی به مرور تمام تاریخ رویدادها نیست (p. 393).

#### بررسی Accumulating snapshot برای workflow پیچیده

در این بخش، Workflow معمول ۵ تا ۱۰ milestone دارد؛ در workflow ناپایدار، dateهای مهم برای filter حفظ و بقیه به lag تبدیل می‌شوند. برای ۲۰ milestone، ۱۹۰ lag دوطرفه‌ی مرتب ممکن است، اما ذخیره‌ی ۱۹ lag از anchor شروع کافی است (pp. 393–394).

در این بخش، Lag از B تا C برابر A-to-C منهای A-to-B است. Null در هر ورودی، نتیجه را null می‌کند چون milestone رخ نداده است؛ count یا average روی مجموعه‌ی خسارت‌ها این null را به‌درستی نادیده می‌گیرد (p. 394).

#### بررسی Accumulating snapshot بازه‌ی زمانی

در این بخش، Accumulating استاندارد وضعیت فعلی را خوب و وضعیت گذشته را از بین می‌برد. با snapshot start و end و current flag، هر تغییر به‌جای overwrite یک ردیف تازه می‌سازد؛ ردیف قبلی end و flag به‌روز می‌شود و ردیف جدید وضعیت را برای یک timespan نگه می‌دارد (pp. 394–395).

در این بخش، View با current flag نمای معمول فعلی و فیلتر start/end وضعیت در تاریخ دلخواه را می‌دهد. هزینه، نگهداری پیچیده‌تر از snapshot کلاسیک است (p. 395).

#### بررسی Periodic snapshot به‌جای accumulating snapshot

خسارت بلندمدت disability یا bodily injury ممکن است چند سال ادامه یابد. Grain یک ردیف برای هر active claim در فاصله‌ی منظم مانند ماه، و fact مانند amount claimed و amount paid و reserve change مربوط به همان period است (p. 395).

### بررسی Periodic snapshot تلفیقی policy و خسارت

![Fact تلفیقی premium و loss با dimension مشترک و وضعیت policy و خسارت](../figures/16-10.png)

*Figure 16-10 (p. 396): written و earned premium با paid و collected claim در grain مشترک ماهانه تلفیق می‌شوند.*

در این بخش، Consolidated fact برای drill across مکرر profit ساخته می‌شود و dimensionهایش به پایین‌ترین grain مشترک دو process محدود است. ابتدا atomic modelهای جداگانه تحویل می‌شوند و سپس این جدول برای ease of use و performance ساخته می‌شود؛ درستی معنای پایه به consolidation واگذار نمی‌شود (pp. 395–396).

### رویداد factless تصادف

در این بخش، Accident involvement رابطه‌ی چندبه‌چند loss party و loss item را ثبت می‌کند. Loss party role مشخص می‌کند فرد passenger یا witness یا legal representation است و count همیشه ۱ aggregation را ساده می‌کند (p. 396).

این طرح تعداد آزاد شرکت‌کننده و خودرو را پشتیبانی می‌کند. اگر grain یک ردیف برای هر accident claim حفظ شود، claimant group و loss party group bridge جای چند ردیف involvement را می‌گیرند؛ انتخاب به پرسش و grain لازم بستگی دارد (pp. 396–397).

### خطاهای رایج مدل‌سازی ابعادی که باید اجتناب شوند

فهرست پایانی از خطای کم‌اهمیت‌تر به مهم‌ترین می‌رود، اما حتی خطای پایین فهرست نیز می‌تواند DW/BI را آسیب‌پذیر کند (p. 397).

#### خطای ۱۰: قرار دادن attribute متنی در fact

در این بخش، Measurement عددی به fact و context متنی به dimension می‌رود. Code یا pseudo-number بر اساس کارکرد تصمیم‌گیری می‌شود: محاسبه به fact، filter و label به dimension. Comment واقعی نیز نباید در مسیر اصلی fact بماند (p. 397).

#### خطای ۹: محدود کردن descriptor کامل برای صرفه‌جویی فضا

در این بخش، Dimension معمولاً به‌مراتب کوچک‌تر از fact است؛ حذف descriptor برای فضا، قابلیت browsing و filter و heading را قربانی می‌کند. هر code باید متن خوانا داشته باشد (p. 398).

#### خطای ۸: شکستن hierarchy به چند dimension

در این بخش، Hierarchy با عمق ثابت در flat dimension در grain پایین نگه داشته می‌شود؛ snowflake جدول‌های کوچک‌تر می‌سازد، اما مسیر طبیعی کاربر را پیچیده می‌کند. چند rollup هم‌زمان با label روشن می‌توانند در همان dimension بمانند (p. 398).

#### خطای ۷: نادیده گرفتن ردیابی تغییر dimension

کاربر اغلب اثر تغییر را می‌خواهد و type 1 به‌تنهایی کافی نیست. Type 2 و type 3 برای تاریخ و mini-dimension برای attribute پرتغییر بسته به معنای business انتخاب می‌شوند (p. 398).

#### خطای ۶: حل همه‌ی مشکلات performance با hardware بیشتر

در این بخش، Aggregate و partition و index و DBMS مناسب و memory و CPU و parallelism باید متوازن باشند. Hardware گران‌تر جای طرح aggregate و اصول physical design را نمی‌گیرد (p. 399).

#### خطای ۵: استفاده از operational key برای join

در این بخش، Operational key یا ترکیب آن با effective date نباید join فیزیکی fact و dimension شود. Surrogate key صحیح ساده است؛ date dimension استثنای این قاعده است (p. 399).

#### خطای ۴: اعلام و رعایت نکردن grain

هر fact table باید process و grain اتمی صریح داشته باشد و dimension وفادار به همان grain باشد. افزودن total دوره‌ی بلند یا منطقه‌ی بزرگ به ردیف اتمی باعث overcount در aggregation می‌شود؛ هر grain، fact مستقل می‌خواهد (p. 399).

#### خطای ۳: طراحی مدل ابعادی بر اساس report

مدل بر physics فرایند measurement تکیه دارد، نه چیدمان report. ساختن صدها fact برای reportهای مشابه، extract تکراری و batch window غیرقابل‌کنترل می‌سازد؛ atomic model با تعداد محدود aggregate پاسخ منعطف‌تری است (p. 400).

#### خطای ۲: انتظار کوئری داده‌ی اتمی normalized از کاربر

در این بخش، Atomic data بیشترین dimensionality را دارد، ولی normalized model برای ETL kitchen است، نه presentation. Aggregation dimension حذف می‌کند و drill down خودکار از summary به 3NF جای طرح ابعادی اتمی را نمی‌گیرد (p. 400).

#### خطای ۱: conform نکردن fact و dimension

در این بخش، Revenue از دو منبع فقط وقتی نام مشترک می‌گیرد که تعریف دقیقاً یکی باشد. Dimension مشترک باید identical یا subset سازگار باشد تا drill across، افزودن منبع تازه و همکاری فناوری‌های متفاوت ممکن شود؛ بدون آن، silo دوباره ساخته شده است (pp. 400–401).

### جمع‌بندی

در این بخش، Insurance بستری برای ترکیب grain و snapshot و role playing و SCD و bridge و supertype/subtype و junk و audit و factless و consolidated fact است. پس از تسلط بر این تکنیک‌ها، فصل بعدی به مجموعه‌ی فعالیت‌های پروژه‌ی DW/BI فراتر از modeling می‌رود (p. 401).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Policy transaction | جزئیات هر رویداد و تغییر | استخراج وضعیت و earned revenue دشوار (pp. 383–386) |
| Premium periodic snapshot | Written و earned ماهانه آماده | منبع و قواعد revenue recognition جدا (pp. 385–387) |
| Claim accumulating snapshot | وضعیت و lag کل خسارت مستقیم | وضعیت میانی در update از بین می‌رود (pp. 392–395) |
| Timespan snapshot | بازسازی وضعیت در تاریخ دلخواه | Insert و مدیریت start/end/flag پیچیده‌تر (pp. 394–395) |
| Periodic برای خسارت بلندمدت | روند ماهانه‌ی خسارت چندساله | یک ردیف تکراری در هر interval (p. 395) |
| Subtype fact برای premium | Fact اختصاصی بدون null انبوه | جدول فیزیکی بیشتر برای هر خط (p. 387) |
| Consolidated premium/loss | Drill across و profit ساده | فقط dimension مشترک و پس از atomic model (pp. 395–396) |

## فراتر از کتاب

- از نظر vault انتخاب snapshot باید از «حافظه‌ی موردنیاز پرسش» شروع شود: transaction حافظه‌ی رویداد، accumulating حافظه‌ی آخرین وضعیت، timespan حافظه‌ی وضعیت در بازه‌ها و periodic حافظه‌ی مقطع‌های منظم است. نام جدول به‌تنهایی این قرارداد را تضمین نمی‌کند و grain و قاعده‌ی update باید همراه آن مستند شوند.
- فرمول ذخیره‌ی lag از یک anchor فشردگی و قابلیت محاسبه را با محدودیت null معاوضه می‌کند. در گزارش باید میان lag صفر و lag نامعلوم تفاوت روشن بماند؛ حذف null در average به معنای رخداد فوری milestone نیست.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۴](04-inventory.md) سه نوع fact table، [فصل ۵](05-procurement.md) SCD و mini-dimension، [فصل ۶](06-order-management.md) role playing و audit، [فصل ۷](07-accounting.md) consolidated fact، [فصل ۱۰](10-financial-services.md) supertype/subtype، [فصل ۱۴](14-healthcare.md) claim و diagnosis bridge و [فصل ۱۸](18-dimensional-modeling-process-and-tasks.md) شیوه‌ی ساخت و اعتبارسنجی این مدل‌ها را پیوند می‌دهند.

> **In practice:** در reference stack، transactionهای اتمی در Gold و snapshot ماهانه یا accumulating در مدل جدا با grain صریح منتشر می‌شوند. SQL transformation در warehouse و Airflow مسئول roll forward و start/end/flag است؛ reconciliation با source و uniqueness روی grain، gate بین Silver و Gold می‌شوند. Partition ماهانه‌ی ClickHouse و aggregate برای کوئری مکرر استفاده می‌شود، اما metric مالی از منبع و قاعده‌ی تأییدشده می‌آید و با drill across ناسازگار ساخته نمی‌شود.
>
> **Your turn:** تیم برای نمایش وضعیت خسارت در هر روز گذشته، accumulating snapshot را فقط overwrite می‌کند و تاریخ تغییرات status از بین رفته است. کمترین تغییر مدل چیست؟
>
> *Answer:* Snapshot start و end و current flag اضافه شود؛ هنگام تغییر، ردیف current قبلی بسته و ردیف تازه درج شود تا view فعلی و بازسازی تاریخ دلخواه هر دو ممکن شوند (pp. 394–395).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا premium snapshot صرفاً خلاصه‌ی policy transaction نیست؟**

   *Answer:* پرداخت پیش از خدمت و قواعد revenue recognition باعث می‌شود written و earned رابطه‌ی ساده با تک‌تک transaction نداشته باشند؛ snapshot معمولاً از operational source جدا می‌آید (pp. 378 و 386–387).

2. **در مثال قرارداد ۶۰۰ دلاری، written و earned فوریه چقدر است؟**
   - [ ] هر دو ۵۰ دلار
   - [x] گزینه‌ی written صفر و earned ۵۰ دلار
   - [ ] گزینه‌ی written ۶۰۰ و earned صفر دلار

   *Answer:* فروش در ژانویه ثبت شده، اما خدمت هر ماه ۵۰ دلار earned می‌سازد (p. 387).

3. **چرا appraised value خانه fact و value range آن dimension است؟**

   *Answer:* مقدار واقعی پیوسته و قابل‌تغییر و قابل‌محاسبه است، اما range برای filter و grouping و label descriptor است (p. 382).

4. **چطور ۱۹ lag از anchor، فاصله‌ی B تا C را می‌دهد؟**

   *Answer:* مقدار A-to-C منهای A-to-B محاسبه می‌شود؛ اگر یکی null باشد نتیجه نیز null است، چون حداقل یک milestone رخ نداده است (p. 394).

5. **چه زمانی periodic snapshot از accumulating برای claim مناسب‌تر است؟**

   *Answer:* وقتی claim عمر چندساله دارد و amount claimed و paid و reserve change هر بازه‌ی منظم باید تحلیل شود، یک ردیف برای هر active claim در هر interval ساخته می‌شود (p. 395).

6. **چرا افزودن total ماهانه به ردیف transaction اتمی خطاست؟**

   *Answer:* Grain مخلوط می‌شود و aggregation خودکار، total بالادستی را همراه اندازه‌های اتمی دوباره می‌شمارد؛ هر grain جدول مستقل می‌خواهد (p. 399).
